import pytest
from exercise import CostGuard


def test_costs_accumulate():
    guard = CostGuard(1.0, 1.0, 5.0)
    guard.record({"input": 100_000, "output": 0})
    guard.record({"input": 100_000, "output": 0})
    assert guard.spent == pytest.approx(0.2)


def test_output_price_and_reasoning_tokens():
    guard = CostGuard(100.0, 1.0, 5.0)
    guard.record({"input": 0, "output": 100_000, "reasoning": 100_000})
    assert guard.spent == pytest.approx(1.0)


def test_blocks_after_budget():
    guard = CostGuard(0.01, 1.0, 5.0)
    guard.record({"input": 20_000, "output": 0})
    assert not guard.allow()
