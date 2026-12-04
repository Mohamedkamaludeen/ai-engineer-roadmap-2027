from exercise import fairness


def rows(group, tp, fn, fp, tn):
    make = lambda label, decision, n: [{"group": group, "label": label, "decision": decision}] * n
    return make(1, 1, tp) + make(1, 0, fn) + make(0, 1, fp) + make(0, 0, tn)


def test_worked_example():
    r = fairness(rows("a", 30, 10, 10, 50) + rows("b", 18, 14, 6, 42))
    assert r["groups"]["a"] == {"n": 100, "selection_rate": 0.4, "tpr": 0.75, "fpr": 0.167}
    assert r["groups"]["b"]["selection_rate"] == 0.3
    assert r["impact_ratio"] == 0.75 and r["tpr_gap"] == 0.188 and r["fpr_gap"] == 0.042


def test_small_groups_are_flagged_and_excluded():
    r = fairness(rows("a", 20, 10, 10, 10) + rows("b", 20, 10, 10, 10) + rows("c", 0, 3, 0, 2))
    assert r["small_groups"] == ["c"] and r["impact_ratio"] == 1.0 and r["groups"]["c"]["n"] == 5


def test_missing_labels_and_single_group():
    r = fairness(rows("a", 40, 0, 0, 0))
    assert r["groups"]["a"]["fpr"] is None and r["impact_ratio"] is None and r["tpr_gap"] is None


def test_nobody_selected():
    assert fairness(rows("a", 0, 20, 0, 20) + rows("b", 0, 20, 0, 20))["impact_ratio"] is None
