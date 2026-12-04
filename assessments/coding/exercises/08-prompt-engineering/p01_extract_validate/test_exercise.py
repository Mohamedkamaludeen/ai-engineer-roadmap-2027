import json

import pytest
from exercise import ExtractionError, Invoice, extract

GOOD = {"number": "A-1", "currency": "EUR", "items": [{"description": "x", "amount": 10.0}], "total": 10.0}


def fake(*answers):
    calls = []

    def model(messages):
        calls.append(messages)
        return answers[min(len(calls), len(answers)) - 1]

    model.calls = calls
    return model


def test_valid_first_time():
    model = fake(json.dumps(GOOD))
    assert isinstance(extract(model, "t"), Invoice) and len(model.calls) == 1


def test_code_fences_are_removed():
    assert extract(fake(f"```json\n{json.dumps(GOOD)}\n```"), "t").number == "A-1"


def test_repair_message_contains_reason():
    bad = {**GOOD, "total": 99.0}
    model = fake(json.dumps(bad), json.dumps(GOOD))
    assert extract(model, "t").total == 10.0
    assert "89.00" in model.calls[1][-1]["content"]
    assert model.calls[1][-2]["role"] == "assistant"


def test_gives_up_after_limit():
    model = fake("not json")
    with pytest.raises(ExtractionError):
        extract(model, "t", max_repairs=2)
    assert len(model.calls) == 3


def test_source_text_reaches_the_model():
    model = fake(json.dumps(GOOD))
    extract(model, "Invoice A-1 over ten euros")
    assert "ten euros" in model.calls[0][-1]["content"]
