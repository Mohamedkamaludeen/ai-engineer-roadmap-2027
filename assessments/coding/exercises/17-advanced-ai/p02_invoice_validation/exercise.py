"""Invoice validation and routing (task 17.p02)

The problem is described in assessments/coding/17-advanced-ai.md
"""
from decimal import Decimal


def validate(invoice, known_suppliers, seen, today):
    raise NotImplementedError


def route(invoice, issues):
    raise NotImplementedError


if __name__ == "__main__":
    suppliers = {"Northwind Paper": "GB33BUKB20201555555555"}
    invoice = {"supplier": "Northwind Paper", "iban": "GB94BARC10201530093459", "number": "A-310", "date": "2027-02-11",
               "lines": [{"qty": "40", "price": "4.25"}], "tax_rate": "0.20", "net": "170.00", "tax": "34.00", "total": "240.00"}
    issues = validate(invoice, suppliers, set(), "2027-02-20")
    print(issues, "->", route(invoice, issues))
