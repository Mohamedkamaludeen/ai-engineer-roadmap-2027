"""A tiny data quality gate (task 03.p03)

The problem is described in assessments/coding/03-data-engineering.md
"""
def check(rows, rules):
    raise NotImplementedError


if __name__ == "__main__":
    rules = {
        "id": {"required": True, "type": int, "unique": True},
        "amount": {"required": True, "type": float, "min": 0.0},
        "currency": {"required": True, "allowed": {"EUR", "USD"}},
    }
    rows = [
        {"id": 1, "amount": 12.5, "currency": "EUR"},
        {"id": 1, "amount": -3.0, "currency": "eur"},
        {"id": 2, "amount": None, "currency": "USD"},
    ]
    result = check(rows, rules)
    print(len(result["valid"]), "valid")
    for index, reasons in result["rejected"]:
        print(index, reasons)
