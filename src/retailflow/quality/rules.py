from __future__ import annotations

import pandas as pd


VALID_ORDER_STATUS = {"created", "paid", "shipped", "delivered", "cancelled"}
VALID_PAYMENT_STATUS = {"approved", "refused", "refunded"}


def require_columns(df: pd.DataFrame, required_columns: list[str], dataset_name: str) -> None:
    missing = sorted(set(required_columns) - set(df.columns))
    if missing:
        joined = ", ".join(missing)
        raise ValueError(f"{dataset_name} missing required columns: {joined}")


def find_nulls(df: pd.DataFrame, columns: list[str], dataset_name: str) -> pd.DataFrame:
    rows = []
    for column in columns:
        invalid = df[df[column].isna()]
        for index in invalid.index:
            rows.append(
                {
                    "dataset_name": dataset_name,
                    "row_number": int(index) + 2,
                    "rule_name": "not_null",
                    "column_name": column,
                    "invalid_value": None,
                }
            )
    return pd.DataFrame(rows)


def find_invalid_values(
    df: pd.DataFrame,
    column: str,
    allowed_values: set[str],
    dataset_name: str,
) -> pd.DataFrame:
    invalid = df[~df[column].isin(allowed_values)]
    return pd.DataFrame(
        [
            {
                "dataset_name": dataset_name,
                "row_number": int(index) + 2,
                "rule_name": "allowed_values",
                "column_name": column,
                "invalid_value": row[column],
            }
            for index, row in invalid.iterrows()
        ]
    )


def find_negative_values(df: pd.DataFrame, column: str, dataset_name: str) -> pd.DataFrame:
    invalid = df[df[column] < 0]
    return pd.DataFrame(
        [
            {
                "dataset_name": dataset_name,
                "row_number": int(index) + 2,
                "rule_name": "non_negative",
                "column_name": column,
                "invalid_value": str(row[column]),
            }
            for index, row in invalid.iterrows()
        ]
    )
