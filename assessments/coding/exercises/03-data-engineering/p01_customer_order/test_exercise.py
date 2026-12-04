import pandas as pd
from exercise import customer_features


def frame():
    return pd.DataFrame({
        "customer_id": ["b", "a", "a", "a", "c"],
        "amount": [5.0, 10.0, 20.0, 999.0, 7.0],
        "created_at": pd.to_datetime(["2027-01-10", "2027-01-01", "2027-01-05", "2027-02-01", "2027-03-01"]),
    })


def test_only_past_orders_are_used():
    result = customer_features(frame(), "2027-02-01")
    assert result.loc["a", "total"] == 30.0
    assert "c" not in result.index


def test_columns_and_values():
    result = customer_features(frame(), "2027-02-01")
    assert list(result.columns) == ["n_orders", "total", "avg_amount", "days_since_last"]
    assert result.loc["a"].tolist() == [2, 30.0, 15.0, 27]


def test_sorted_index():
    assert customer_features(frame(), "2027-12-01").index.tolist() == ["a", "b", "c"]


def test_input_is_not_modified():
    data = frame()
    customer_features(data, "2027-02-01")
    pd.testing.assert_frame_equal(data, frame())


def test_no_history():
    assert customer_features(frame(), "2020-01-01").empty
