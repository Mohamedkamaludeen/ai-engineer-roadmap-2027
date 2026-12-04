from exercise import max_load, summarise


def test_percentiles():
    rows = summarise([(10, i / 10, True) for i in range(1, 21)])
    assert rows == [{"rps": 10, "n": 20, "p50": 1.0, "p95": 1.9, "error_rate": 0.0}]


def test_errors_are_excluded_from_latency():
    row = summarise([(5, 1.0, True), (5, 30.0, False)])[0]
    assert row["p95"] == 1.0 and row["error_rate"] == 0.5


def test_all_failed():
    assert summarise([(5, 1.0, False)])[0] == {"rps": 5, "n": 1, "p50": None, "p95": None, "error_rate": 1.0}


def test_max_load_stops_at_the_first_violation():
    rows = [{"rps": r, "p95": p, "error_rate": e} for r, p, e in [(5, 1, 0), (10, 2, 0.01), (20, 9, 0), (30, 1, 0)]]
    assert max_load(rows, 2, 0.01) == 10
    assert max_load(rows, 0.5, 0.01) is None
