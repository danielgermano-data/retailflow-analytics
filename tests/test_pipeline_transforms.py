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
