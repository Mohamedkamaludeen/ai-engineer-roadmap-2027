from exercise import diff_interval


def test_is_reproducible():
    a, b = [1, 0] * 50, [0, 1] * 50
    assert diff_interval(a, b) == diff_interval(a, b)


def test_interval_has_realistic_width():
    a = [1, 0] * 50
    b = [0, 1] * 50
    low, high = diff_interval(a, b)
    assert low < -0.1 and high > 0.1


def test_identical_models_have_zero_width():
    a = [1, 0, 1, 1] * 25
    assert diff_interval(a, list(a)) == (0.0, 0.0)
