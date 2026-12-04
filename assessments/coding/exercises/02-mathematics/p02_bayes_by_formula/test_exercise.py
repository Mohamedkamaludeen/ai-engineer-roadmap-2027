import pytest
from exercise import posterior, simulate


def test_fraud_example():
    assert posterior(0.01, 0.9, 0.05) == pytest.approx(0.1538, abs=1e-4)


def test_certain_prior():
    assert posterior(1.0, 0.5, 0.5) == pytest.approx(1.0)


def test_no_positives_possible():
    assert posterior(0.0, 0.9, 0.0) == 0.0


def test_perfect_specificity_means_certainty():
    assert posterior(0.001, 0.1, 0.0) == pytest.approx(1.0)


def test_simulation_agrees_with_formula():
    assert simulate(0.1, 0.8, 0.1, 60_000, seed=1) == pytest.approx(posterior(0.1, 0.8, 0.1), abs=0.02)


def test_simulation_without_positives():
    assert simulate(0.0, 1.0, 0.0, 100) == 0.0
