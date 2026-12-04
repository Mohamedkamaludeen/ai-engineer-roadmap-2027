import pytest
from exercise import TokenBudget


def make():
    now = [0.0]
    budget = TokenBudget(lambda: now[0])
    budget.configure("a", per_minute=600, burst=1000)
    budget.configure("b", per_minute=600, burst=1000)
    return budget, now


def test_burst_then_wait():
    budget, now = make()
    assert budget.reserve("a", 1000)[0]
    assert budget.reserve("a", 100) == (False, 10)
    now[0] = 10
    assert budget.reserve("a", 100)[0]


def test_tenants_are_isolated():
    budget, _ = make()
    budget.reserve("a", 1000)
    assert budget.reserve("b", 1000)[0]


def test_unused_tokens_return():
    budget, _ = make()
    _, rid = budget.reserve("a", 1000)
    budget.settle(rid, 200)
    assert budget.reserve("a", 800)[0]


def test_overuse_is_charged():
    budget, _ = make()
    _, rid = budget.reserve("a", 500)
    budget.settle(rid, 1200)
    assert budget.reserve("a", 100) == (False, 30)


def test_limits_and_errors():
    budget, now = make()
    with pytest.raises(ValueError):
        budget.reserve("a", 1001)
    with pytest.raises(KeyError):
        budget.reserve("nobody", 1)
    _, rid = budget.reserve("a", 10)
    budget.settle(rid, 10)
    with pytest.raises(KeyError):
        budget.settle(rid, 10)
    now[0] = 10_000
    assert budget.reserve("a", 1000)[0] and not budget.reserve("a", 1)[0]
