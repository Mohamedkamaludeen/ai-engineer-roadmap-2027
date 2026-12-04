import pytest
from exercise import corrected_pass_rate, judge_report


def test_kappa_example():
    human = [True] * 50 + [False] * 50
    judge = [True] * 40 + [False] * 10 + [True] * 10 + [False] * 40
    assert judge_report(human, judge) == {"agreement": 0.8, "kappa": 0.6, "tpr": 0.8, "tnr": 0.8}


def test_lenient_judge_has_high_agreement_and_low_tnr():
    human = [True] * 90 + [False] * 10
    judge = [True] * 97 + [False] * 3
    r = judge_report(human, judge)
    assert r["agreement"] == 0.93 and r["tnr"] == 0.3 and r["kappa"] < 0.5


def test_only_good_outputs():
    assert judge_report([True, True], [True, True]) == {"agreement": 1.0, "kappa": 1.0, "tpr": 1.0, "tnr": None}


def test_correction():
    assert corrected_pass_rate(0.97, 1.0, 0.3) == pytest.approx(0.9)
    assert corrected_pass_rate(0.5, 0.5, 0.5) is None
    assert corrected_pass_rate(0.99, 0.9, 0.9) == 1.0


def test_invalid():
    with pytest.raises(ValueError):
        judge_report([True], [])
