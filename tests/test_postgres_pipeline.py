"""End-to-end checks against an explicitly disposable PostgreSQL database."""

import os

import psycopg
import pytest

from retailflow import run_pipeline


def test_pipeline_sql_and_multi_item_revenue(monkeypatch):
    url = os.getenv("TEST_DATABASE_URL")
    if not url:
        pytest.skip("Set TEST_DATABASE_URL to a disposable PostgreSQL database")
    data = run_pipeline.read_raw_data()
    import pandas as pd

    data["order_items"] = pd.concat(
        [data["order_items"], data["order_items"].iloc[[0]]], ignore_index=True
    )
    data["payments"].loc[0, "payment_amount"] = -1
    monkeypatch.setattr(run_pipeline, "read_raw_data", lambda: data)
    monkeypatch.setenv("DATABASE_URL", url.replace("postgresql://", "postgresql+psycopg://"))
    run_pipeline.run()
    with psycopg.connect(url) as conn:
        for path in sorted((run_pipeline.SQL_DIR / "gold").glob("*.sql")):
            assert conn.execute(path.read_text()).description is not None
        expected = (
            data["orders"]
            .loc[
                data["orders"]["status"].isin(["created", "paid", "shipped", "delivered"]),
                "total_amount",
            ]
            .sum()
        )
        actual = conn.execute(
            "SELECT sum(total_amount) FROM gold.fact_orders WHERE NOT is_cancelled"
        ).fetchone()[0]
        assert float(actual) == expected
        assert (
            conn.execute(
                "SELECT count(*) FROM silver.payments WHERE payment_amount < 0"
            ).fetchone()[0]
            == 0
        )
        assert conn.execute("SELECT count(*) FROM gold.fact_orders").fetchone()[0] == 15
