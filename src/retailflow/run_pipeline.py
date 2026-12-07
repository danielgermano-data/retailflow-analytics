from __future__ import annotations

import pandas as pd

from retailflow.config import DATA_RAW_DIR, SQL_DIR
from retailflow.db import create_db_engine, replace_table, run_sql_file
from retailflow.generate_data import generate_raw_data
from retailflow.quality.rules import (
    VALID_ORDER_STATUS,
    VALID_PAYMENT_STATUS,
    find_invalid_values,
    find_negative_values,
    find_nulls,
    require_columns,
)


def read_raw_data() -> dict[str, pd.DataFrame]:
    if not (DATA_RAW_DIR / "orders.csv").exists():
        generate_raw_data()

    return {
        "customers": pd.read_csv(DATA_RAW_DIR / "customers.csv"),
        "products": pd.read_csv(DATA_RAW_DIR / "products.csv"),
        "orders": pd.read_csv(DATA_RAW_DIR / "orders.csv"),
        "order_items": pd.read_csv(DATA_RAW_DIR / "order_items.csv"),
        "payments": pd.read_csv(DATA_RAW_DIR / "payments.csv"),
        "deliveries": pd.read_csv(DATA_RAW_DIR / "deliveries.csv"),
    }


def validate_data(data: dict[str, pd.DataFrame]) -> pd.DataFrame:
    require_columns(data["customers"], ["customer_id", "customer_name", "email"], "customers")
    require_columns(data["products"], ["product_id", "product_name", "unit_price"], "products")
    require_columns(data["orders"], ["order_id", "customer_id", "order_date", "status"], "orders")
    require_columns(data["payments"], ["order_id", "payment_status", "payment_amount"], "payments")

    issues = [
        find_nulls(data["customers"], ["customer_id", "customer_name", "email"], "customers"),
        find_nulls(data["orders"], ["order_id", "customer_id", "order_date", "status"], "orders"),
        find_invalid_values(data["orders"], "status", VALID_ORDER_STATUS, "orders"),
        find_invalid_values(data["payments"], "payment_status", VALID_PAYMENT_STATUS, "payments"),
        find_negative_values(data["orders"], "total_amount", "orders"),
        find_negative_values(data["payments"], "payment_amount", "payments"),
    ]

    customer_ids = set(data["customers"]["customer_id"])
    invalid_customer_orders = data["orders"][~data["orders"]["customer_id"].isin(customer_ids)]
    issues.append(
        pd.DataFrame(
            [
                {
                    "dataset_name": "orders",
                    "row_number": int(index) + 2,
                    "rule_name": "foreign_key_customer",
                    "column_name": "customer_id",
                    "invalid_value": str(row["customer_id"]),
                }
                for index, row in invalid_customer_orders.iterrows()
            ]
        )
    )

    non_empty = [issue for issue in issues if not issue.empty]
    if not non_empty:
        return pd.DataFrame(
            columns=["dataset_name", "row_number", "rule_name", "column_name", "invalid_value"]
        )
    return pd.concat(non_empty, ignore_index=True)


def build_silver(data: dict[str, pd.DataFrame], issues: pd.DataFrame) -> dict[str, pd.DataFrame]:
    order_issue_rows = issues.loc[issues["dataset_name"] == "orders", "row_number"]
    rejected_indices = [int(row_number) - 2 for row_number in order_issue_rows.tolist()]
    rejected_orders = set(data["orders"].loc[rejected_indices, "order_id"].tolist())

    def clean(name):
        bad_rows = issues.loc[issues["dataset_name"] == name, "row_number"]
        return data[name].drop(index=[int(n) - 2 for n in bad_rows], errors="ignore").copy()

    customers = clean("customers")
    customers["created_at"] = pd.to_datetime(customers["created_at"]).dt.date

    products = data["products"].copy()
    products["unit_price"] = products["unit_price"].astype(float)

    orders = data["orders"][~data["orders"]["order_id"].isin(rejected_orders)].copy()
    orders = orders[orders["customer_id"].isin(customers["customer_id"])]
    orders = orders[orders["status"].isin(VALID_ORDER_STATUS)]
    orders = orders[orders["total_amount"] >= 0]
    orders["order_date"] = pd.to_datetime(orders["order_date"]).dt.date

    order_items = data["order_items"][data["order_items"]["order_id"].isin(orders["order_id"])].copy()
    payments = clean("payments")
    payments = payments[payments["order_id"].isin(orders["order_id"])].copy()
    deliveries = data["deliveries"][data["deliveries"]["order_id"].isin(orders["order_id"])].copy()

    return {
        "customers": customers,
        "products": products,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "deliveries": deliveries,
    }


def build_gold(silver: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    dim_customer = silver["customers"].rename(
        columns={
            "customer_id": "customer_key",
            "customer_name": "customer_name",
        }
    )[["customer_key", "customer_name", "state", "region"]]

    dim_product = silver["products"].rename(columns={"product_id": "product_key"})[
        ["product_key", "product_name", "category", "unit_price"]
    ]

    orders = silver["orders"].copy()
    orders["order_date"] = pd.to_datetime(orders["order_date"])
    dim_time = (
        orders[["order_date"]]
        .drop_duplicates()
        .assign(
            date_key=lambda df: df["order_date"].dt.strftime("%Y%m%d").astype(int),
            year=lambda df: df["order_date"].dt.year,
            month=lambda df: df["order_date"].dt.month,
            day=lambda df: df["order_date"].dt.day,
        )
        [["date_key", "order_date", "year", "month", "day"]]
    )

    fact_orders = (
        orders.merge(silver["payments"], on="order_id", how="left", validate="one_to_one")
        .merge(silver["deliveries"], on="order_id", how="left", validate="one_to_one")
    )
    fact_orders["date_key"] = pd.to_datetime(fact_orders["order_date"]).dt.strftime("%Y%m%d").astype(int)
    fact_orders["is_cancelled"] = fact_orders["status"].eq("cancelled")
    fact_orders["is_late_delivery"] = (
        pd.to_datetime(fact_orders["delivered_at"], errors="coerce")
        > pd.to_datetime(fact_orders["promised_delivery_date"], errors="coerce")
    )

    fact_orders = fact_orders[
        [
            "order_id",
            "date_key",
            "customer_id",
            "total_amount",
            "payment_method",
            "payment_status",
            "status",
            "is_cancelled",
            "is_late_delivery",
        ]
    ].rename(columns={"customer_id": "customer_key", "product_id": "product_key"})

    # Orders and items have different grains. Never repeat an order total per item.
    fact_items = silver["order_items"].merge(
        orders[["order_id", "status"]], on="order_id", validate="many_to_one"
    ).rename(columns={"product_id": "product_key"})
    fact_items["line_amount"] = fact_items["quantity"] * fact_items["unit_price"]
    fact_items["is_cancelled"] = fact_items["status"].eq("cancelled")

    return {
        "fact_order_items": fact_items,
        "dim_customer": dim_customer,
        "dim_product": dim_product,
        "dim_time": dim_time,
        "fact_orders": fact_orders,
    }


def run() -> None:
    engine = create_db_engine()
    run_sql_file(engine, SQL_DIR / "00_schemas.sql")

    data = read_raw_data()
    for table_name, df in data.items():
        replace_table(engine, df, "bronze", table_name)

    issues = validate_data(data)
    replace_table(engine, issues, "audit", "data_quality_issues")

    silver = build_silver(data, issues)
    for table_name, df in silver.items():
        replace_table(engine, df, "silver", table_name)

    gold = build_gold(silver)
    for table_name, df in gold.items():
        replace_table(engine, df, "gold", table_name)

    run_sql_file(engine, SQL_DIR / "99_indexes.sql")

    print("RetailFlow pipeline finished successfully.")
    print(f"Bronze tables loaded: {len(data)}")
    print(f"Data quality issues found: {len(issues)}")
    print(f"Gold tables loaded: {len(gold)}")


if __name__ == "__main__":
    run()
