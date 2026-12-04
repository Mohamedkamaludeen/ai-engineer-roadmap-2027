from exercise import funnel, sessions

EVENTS = [("b", 5, "open"), ("a", 100, "buy"), ("a", 0, "open"), ("a", 10, "search"), ("a", 5000, "open")]


def test_sessions():
    assert sessions(EVENTS, 1800) == [("a", 0, ["open", "search", "buy"]), ("a", 5000, ["open"]), ("b", 5, ["open"])]


def test_gap_boundary():
    assert len(sessions([("a", 0, "x"), ("a", 10, "y")], 10)) == 1
    assert len(sessions([("a", 0, "x"), ("a", 11, "y")], 10)) == 2


def test_equal_times_keep_order():
    assert sessions([("a", 1, "first"), ("a", 1, "second")], 5)[0][2] == ["first", "second"]


def test_funnel():
    s = sessions(EVENTS, 1800)
    assert funnel(s, ["open", "search", "buy"]) == [3, 1, 1]
    assert funnel([("a", 0, ["buy", "open"])], ["open", "buy"]) == [1, 0]


def test_empty():
    assert sessions([], 5) == [] and funnel([], ["a"]) == [0]
