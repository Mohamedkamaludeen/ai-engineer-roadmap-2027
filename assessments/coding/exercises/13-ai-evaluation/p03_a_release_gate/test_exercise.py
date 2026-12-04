from exercise import gate

RULES = {"max_drop": 0.02, "max_slice_drop": 0.1, "min_slice_n": 2, "max_latency_increase": 0.1}


def case(passes, slice="a", critical=False, latency=1.0):
    return {"passes": [bool(p) for p in passes], "slice": slice, "critical": critical, "latency": latency}


def test_identical_results_pass():
    data = {"1": case([1, 1]), "2": case([1, 0])}
    r = gate(data, data, RULES)
    assert r["ok"] and r["overall"] == (0.75, 0.75) and r["worse"] == r["better"] == []


def test_critical_case_has_zero_tolerance():
    base = {"1": case([1, 1, 1], critical=True)}
    r = gate(base, {"1": case([1, 1, 0], critical=True)}, {**RULES, "max_drop": 1, "max_slice_drop": 1})
    assert r["reasons"] == ["critical case 1 at 0.67"]


def test_hidden_slice_regression():
    base = {"1": case([1], "x"), "2": case([1], "x"), "3": case([0], "y"), "4": case([0], "y")}
    cand = {"1": case([0], "x"), "2": case([1], "x"), "3": case([1], "y"), "4": case([0], "y")}
    r = gate(base, cand, RULES)
    assert r["reasons"] == ["slice x dropped by 0.500"] and r["worse"] == ["1"] and r["better"] == ["3"]


def test_small_slices_are_ignored():
    base = {"1": case([1], "x"), "2": case([0], "y"), "3": case([0], "y")}
    cand = {"1": case([0], "x"), "2": case([1], "y"), "3": case([0], "y")}
    assert gate(base, cand, RULES)["ok"]


def test_missing_cases_and_latency():
    base = {"1": case([1]), "2": case([1])}
    r = gate(base, {"1": case([1], latency=1.5)}, RULES)
    assert r["reasons"] == ["missing cases: 2", "latency up 50%"]
