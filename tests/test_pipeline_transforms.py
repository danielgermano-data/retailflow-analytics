from retailflow.generate_data import generate_raw_data
from retailflow.run_pipeline import build_gold, build_silver, read_raw_data, validate_data


def test_pipeline_transform_layers_create_expected_gold_tables(tmp_path, monkeypatch):
    raw_dir = tmp_path / "raw"
    generate_raw_data(raw_dir)

    monkeypatch.setattr("retailflow.run_pipeline.DATA_RAW_DIR", raw_dir)
    data = read_raw_data()
    issues = validate_data(data)
    silver = build_silver(data, issues)
    gold = build_gold(silver)

    assert "fact_orders" in gold
    assert "dim_customer" in gold
    assert "dim_product" in gold
    assert "dim_time" in gold
    assert len(issues) >= 1
    assert gold["fact_orders"]["total_amount"].min() >= 0


def test_multiple_items_do_not_multiply_order_revenue():
    import pandas as pd

    data = read_raw_data()
    first = data["order_items"].iloc[[0]].copy()
    data["order_items"] = pd.concat([data["order_items"], first], ignore_index=True)
    silver = build_silver(data, validate_data(data))
    gold = build_gold(silver)
    assert gold["fact_orders"].order_id.is_unique
    assert gold["fact_orders"].total_amount.sum() == silver["orders"].total_amount.sum()
    assert len(gold["fact_order_items"]) == len(silver["order_items"])


def test_invalid_payment_is_quarantined_without_losing_order():
    data = read_raw_data()
    order_id = data["payments"].loc[0, "order_id"]
    data["payments"].loc[0, "payment_amount"] = -1
    data["payments"].loc[0, "payment_status"] = "invalid"
    issues = validate_data(data)
    silver = build_silver(data, issues)
    assert order_id not in set(silver["payments"].order_id)
    assert order_id in set(silver["orders"].order_id)
    gold = build_gold(silver)
    row = gold["fact_orders"].set_index("order_id").loc[order_id]
    assert __import__("pandas").isna(row.payment_status)


def test_duplicate_payments_fail_explicitly_instead_of_inflating_revenue():
    import pandas as pd
    import pytest

    data = read_raw_data()
    data["payments"] = pd.concat([data["payments"], data["payments"].iloc[[0]]], ignore_index=True)
    with pytest.raises(pd.errors.MergeError):
        build_gold(build_silver(data, validate_data(data)))
