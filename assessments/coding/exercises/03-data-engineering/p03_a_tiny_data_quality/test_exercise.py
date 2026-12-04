from exercise import check

RULES = {
    "id": {"required": True, "type": int, "unique": True},
    "amount": {"required": True, "type": float, "min": 0.0, "max": 1000.0},
    "currency": {"type": str, "allowed": {"EUR", "USD"}},
}


def test_valid_row():
    row = {"id": 1, "amount": 10.0, "currency": "EUR"}
    assert check([row], RULES) == {"valid": [row], "rejected": []}


def test_optional_column_can_be_absent():
    assert check([{"id": 1, "amount": 1.0}], RULES)["rejected"] == []


def test_missing_and_range():
    result = check([{"id": None, "amount": -1.0}], RULES)
    assert result["rejected"] == [(0, ["id: missing", "amount: below min"])]


def test_bool_is_not_an_int():
    assert check([{"id": True, "amount": 1.0}], RULES)["rejected"] == [(0, ["id: wrong type"])]


def test_wrong_type_stops_further_checks():
    assert check([{"id": 1, "amount": "5"}], RULES)["rejected"] == [(0, ["amount: wrong type"])]


def test_duplicates_keep_first():
    rows = [{"id": 1, "amount": 1.0}, {"id": 1, "amount": 2.0}]
    result = check(rows, RULES)
    assert result["valid"] == [rows[0]]
    assert result["rejected"] == [(1, ["id: duplicate"])]


def test_zero_is_not_missing():
    assert check([{"id": 0, "amount": 0.0}], RULES)["rejected"] == []
