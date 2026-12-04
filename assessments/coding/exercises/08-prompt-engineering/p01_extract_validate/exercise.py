"""Extract, validate and repair (task 08.p01)

The problem is described in assessments/coding/08-prompt-engineering.md
"""
from pydantic import BaseModel


class ExtractionError(Exception):
    pass


class Item(BaseModel):
    description: str
    amount: float


class Invoice(BaseModel):
    number: str
    currency: str
    items: list[Item]
    total: float


def extract(call_model, text, max_repairs=1) -> Invoice:
    raise NotImplementedError


if __name__ == "__main__":
    answers = iter([
        '```json\n{"number": "INV-7", "currency": "EUR", "items": [{"description": "Hosting", "amount": 40}], "total": 48}\n```',
        '{"number": "INV-7", "currency": "EUR", "items": [{"description": "Hosting", "amount": 40}, {"description": "VAT", "amount": 8}], "total": 48}',
    ])

    def scripted_model(messages):
        print("call with", len(messages), "messages; last role:", messages[-1]["role"])
        return next(answers)

    invoice = extract(scripted_model, "Invoice INV-7: Hosting 40 EUR, VAT 8 EUR, total 48 EUR")
    print(invoice.number, invoice.currency, [i.amount for i in invoice.items], invoice.total)
