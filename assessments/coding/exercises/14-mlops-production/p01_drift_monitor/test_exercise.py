import random

import pytest
from exercise import bin_edges, monitor, psi


def normal(mean, n, seed, sd=1):
    rng = random.Random(seed)
    return [rng.gauss(mean, sd) for _ in range(n)]


def test_edges():
    assert bin_edges(list(range(100)), 4) == [25, 50, 75]
    assert bin_edges([1] * 50, 5) == [1]


def test_worked_psi():
    ref = [0] * 50 + [1] * 30 + [2] * 20
    cur = [0] * 30 + [1] * 30 + [2] * 40
    assert psi(ref, cur, [1, 2]) == pytest.approx(0.2408, abs=1e-3)


def test_same_distribution_is_ok():
    r = monitor({"x": normal(0, 5000, 1)}, {"x": normal(0, 5000, 2)})
    assert r["x"]["status"] == "ok"


def test_shift_is_detected():
    r = monitor({"x": normal(0, 5000, 1)}, {"x": normal(1, 5000, 2)})
    assert r["x"]["status"] == "alert"


def test_small_or_missing_samples():
    r = monitor({"x": normal(0, 500, 1), "y": normal(0, 500, 1)}, {"x": normal(5, 20, 2)})
    assert r == {"x": {"status": "insufficient", "psi": None}, "y": {"status": "insufficient", "psi": None}}


def test_values_outside_reference_range_do_not_crash():
    assert monitor({"x": normal(0, 500, 1)}, {"x": [99.0] * 200})["x"]["status"] == "alert"
