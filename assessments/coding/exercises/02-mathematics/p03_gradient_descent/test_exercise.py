import pytest
from exercise import fit, gradients, loss, numeric_gradients

XS = [0.0, 1.0, 2.0, 3.0]
YS = [1.0, 3.0, 5.0, 7.0]


def test_analytic_matches_numeric():
    for w, b in [(0.0, 0.0), (1.5, -2.0), (-3.0, 4.0)]:
        assert gradients(w, b, XS, YS) == pytest.approx(numeric_gradients(w, b, XS, YS), abs=1e-4)


def test_gradient_is_zero_at_the_solution():
    assert gradients(2.0, 1.0, XS, YS) == pytest.approx((0.0, 0.0))


def test_recovers_line():
    w, b = fit(XS, YS)
    assert (w, b) == pytest.approx((2.0, 1.0), abs=1e-3)


def test_loss_decreases():
    assert loss(*fit(XS, YS, steps=50), XS, YS) < loss(*fit(XS, YS, steps=5), XS, YS)


def test_large_learning_rate_diverges():
    assert loss(*fit(XS, YS, lr=0.5, steps=50), XS, YS) > loss(0, 0, XS, YS)
