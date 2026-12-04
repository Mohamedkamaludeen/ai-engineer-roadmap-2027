import pandas as pd
from exercise import revenue_by_country


def test_reconciles():
    orders = pd.DataFrame({"customer_id": ["1", "1", "2", "3"], "amount": [10.0, 20.0, 5.0, 8.0]})
    customers = pd.DataFrame({"customer_id": ["1", "1", "2"], "country": ["DE", "DE", "FR"], "updated": [1, 2, 1]})
    result = revenue_by_country(orders, customers)
    assert result.to_dict() == {"DE": 30.0, "FR": 5.0, "UNKNOWN": 8.0}
