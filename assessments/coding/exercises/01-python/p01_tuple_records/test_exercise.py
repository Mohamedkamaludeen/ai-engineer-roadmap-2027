from exercise import summarise


def test_groups_and_averages():
    data = [("a", 20.0, 40.0), ("b", 18.5, 55.0), ("a", 23.0, 38.0)]
    assert summarise(data) == {"a": (2, 21.5, 40.0), "b": (1, 18.5, 55.0)}


def test_preserves_first_seen_order():
    assert list(summarise([("z", 1.0, 1.0), ("a", 1.0, 1.0)])) == ["z", "a"]


def test_empty_input():
    assert summarise([]) == {}


def test_negative_temperatures_and_rounding():
    assert summarise([("x", -1.0, 0.0), ("x", 0.0, 0.0), ("x", 0.0, 0.0)]) == {"x": (3, -0.33, 0.0)}


def test_values_are_tuples():
    assert isinstance(summarise([("x", 1.0, 2.0)])["x"], tuple)
