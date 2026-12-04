import pytest
from exercise import grade

R = [{"name": "correctness", "weight": 40, "minimum": 3}, {"name": "evaluation", "weight": 30, "minimum": 2},
     {"name": "docs", "weight": 30, "minimum": 0}]


def test_pass():
    assert grade(R, {"correctness": 4, "evaluation": 3, "docs": 2}) == {"percent": 77.5, "passed": True, "reasons": []}


def test_minimum_blocks_a_good_total():
    r = grade(R, {"correctness": 2, "evaluation": 4, "docs": 4})
    assert r == {"percent": 80.0, "passed": False, "reasons": ["correctness below minimum (2 < 3)"]}


def test_missing_and_low_total():
    r = grade(R, {"correctness": 3})
    assert r["reasons"] == ["missing score: evaluation", "missing score: docs", "total below 70%"]


def test_invalid():
    with pytest.raises(ValueError):
        grade(R, {"docs": 5})
    with pytest.raises(ValueError):
        grade(R[:2], {})
