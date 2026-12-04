"""Revenue that does not reconcile (task 03.p05)

The problem is described in assessments/coding/03-data-engineering.md
"""
import pandas as pd


def revenue_by_country(orders, customers):
    merged = orders.merge(customers, on="customer_id", how="inner")
    return merged.groupby("country")["amount"].sum()


if __name__ == "__main__":
    orders = pd.DataFrame({"customer_id": ["1", "1", "2", "3"], "amount": [10.0, 20.0, 5.0, 8.0]})
    customers = pd.DataFrame({"customer_id": ["1", "1", "2"], "country": ["DE", "DE", "FR"], "updated": [1, 2, 1]})
    print(revenue_by_country(orders, customers))
