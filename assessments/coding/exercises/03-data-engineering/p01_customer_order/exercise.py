"""Customer order features (task 03.p01)

The problem is described in assessments/coding/03-data-engineering.md
"""
import pandas as pd


def customer_features(orders: pd.DataFrame, as_of) -> pd.DataFrame:
    raise NotImplementedError


if __name__ == "__main__":
    orders = pd.DataFrame({
        "customer_id": ["c1", "c2", "c1", "c2", "c3"],
        "amount": [20.0, 35.5, 14.25, 80.0, 12.0],
        "created_at": pd.to_datetime(["2027-01-03", "2027-01-08", "2027-01-20", "2027-02-11", "2027-01-30"]),
    })
    print(customer_features(orders, "2027-02-01").to_string())
