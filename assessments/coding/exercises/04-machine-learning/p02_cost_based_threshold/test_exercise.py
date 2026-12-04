from exercise import best_threshold

Y = [0, 0, 1, 0, 1, 1]
S = [0.1, 0.3, 0.35, 0.6, 0.7, 0.9]


def test_equal_costs():
    assert best_threshold(Y, S, 1, 1) == (0.7, 1)


def test_expensive_misses_lower_the_threshold():
    assert best_threshold(Y, S, 1, 20) == (0.35, 1)


def test_expensive_alerts_raise_the_threshold():
    threshold, cost = best_threshold(Y, S, 50, 1)
    assert threshold == 0.7 and cost == 1


def test_flag_nothing_when_no_positives():
    assert best_threshold([0, 0], [0.2, 0.9], 1, 1) == (1.01, 0)


def test_separable():
    assert best_threshold([0, 1], [0.2, 0.8], 5, 5) == (0.8, 0)
