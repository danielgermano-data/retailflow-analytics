import pandas as pd
import pytest

from retailflow.quality.rules import find_invalid_values, find_negative_values, require_columns


def test_require_columns_raises_for_missing_column():
    df = pd.DataFrame({"id": [1]})

    with pytest.raises(ValueError, match="missing required columns"):
        require_columns(df, ["id", "name"], "sample")


def test_find_invalid_values_returns_invalid_rows():
    df = pd.DataFrame({"status": ["paid", "wrong"]})

    result = find_invalid_values(df, "status", {"paid"}, "orders")

    assert len(result) == 1
    assert result.iloc[0]["invalid_value"] == "wrong"


def test_find_negative_values_returns_negative_rows():
    df = pd.DataFrame({"amount": [10, -5, 0]})

    result = find_negative_values(df, "amount", "payments")

    assert len(result) == 1
    assert result.iloc[0]["rule_name"] == "non_negative"
