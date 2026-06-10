from __future__ import annotations

from datetime import date, timedelta
import random

import pandas as pd

from retailflow.config import DATA_RAW_DIR


RANDOM_SEED = 42


def generate_raw_data(output_dir=DATA_RAW_DIR) -> None:
    random.seed(RANDOM_SEED)
    output_dir.mkdir(parents=True, exist_ok=True)

    customers = pd.DataFrame(
        [
            [1, "Ana Souza", "ana.souza@email.com", "SP", "Sudeste", "2026-01-05"],
            [2, "Bruno Lima", "bruno.lima@email.com", "RJ", "Sudeste", "2026-01-08"],
            [3, "Carla Mendes", "carla.mendes@email.com", "MG", "Sudeste", "2026-01-11"],
            [4, "Diego Alves", "diego.alves@email.com", "PR", "Sul", "2026-01-15"],
            [5, "Fernanda Rocha", "fernanda.rocha@email.com", "BA", "Nordeste", "2026-01-20"],
        ],
        columns=["customer_id", "customer_name", "email", "state", "region", "created_at"],
    )

    products = pd.DataFrame(
        [
            [101, "Notebook Pro 14", "Eletronicos", 5200.00],
            [102, "Mouse Sem Fio", "Acessorios", 120.00],
            [103, "Monitor 27", "Eletronicos", 1650.00],
            [104, "Cadeira Ergonomica", "Moveis", 980.00],
            [105, "Teclado Mecanico", "Acessorios", 380.00],
        ],
        columns=["product_id", "product_name", "category", "unit_price"],
    )

    start = date(2026, 2, 1)
    orders = []
    order_items = []
    payments = []
    deliveries = []

    for order_id in range(1001, 1016):
        customer_id = random.randint(1, 5)
        order_date = start + timedelta(days=random.randint(0, 28))
        status = random.choice(["created", "paid", "shipped", "delivered", "cancelled"])
        product_id = random.choice(products["product_id"].tolist())
        quantity = random.randint(1, 3)
        unit_price = float(products.loc[products["product_id"] == product_id, "unit_price"].iloc[0])
        total_amount = quantity * unit_price

        orders.append([order_id, customer_id, order_date.isoformat(), status, round(total_amount, 2)])
        order_items.append([order_id, product_id, quantity, round(unit_price, 2)])

        payment_status = "refunded" if status == "cancelled" else random.choice(["approved", "approved", "refused"])
        payments.append([order_id, random.choice(["credit_card", "pix", "boleto"]), payment_status, round(total_amount, 2)])

        promised_date = order_date + timedelta(days=random.randint(3, 8))
        delivered_date = promised_date + timedelta(days=random.choice([-1, 0, 1, 2, 5]))
        if status == "cancelled":
            delivered = None
        else:
            delivered = delivered_date.isoformat()
        deliveries.append([order_id, promised_date.isoformat(), delivered])

    orders_df = pd.DataFrame(
        orders,
        columns=["order_id", "customer_id", "order_date", "status", "total_amount"],
    )
    order_items_df = pd.DataFrame(
        order_items,
        columns=["order_id", "product_id", "quantity", "unit_price"],
    )
    payments_df = pd.DataFrame(
        payments,
        columns=["order_id", "payment_method", "payment_status", "payment_amount"],
    )
    deliveries_df = pd.DataFrame(
        deliveries,
        columns=["order_id", "promised_delivery_date", "delivered_at"],
    )

    # Intentional bad records to demonstrate data quality checks.
    orders_df.loc[len(orders_df)] = [1016, 999, "2026-02-15", "invalid_status", -50.00]
    payments_df.loc[len(payments_df)] = [1016, "pix", "approved", -50.00]

    customers.to_csv(output_dir / "customers.csv", index=False)
    products.to_csv(output_dir / "products.csv", index=False)
    orders_df.to_csv(output_dir / "orders.csv", index=False)
    order_items_df.to_csv(output_dir / "order_items.csv", index=False)
    payments_df.to_csv(output_dir / "payments.csv", index=False)
    deliveries_df.to_csv(output_dir / "deliveries.csv", index=False)


if __name__ == "__main__":
    generate_raw_data()
