import asyncio
import time

import pytest
from exercise import AllFailed, Fatal, Retryable, ask


async def good(prompt):
    return prompt.upper()


async def slow(prompt):
    await asyncio.sleep(10)


def failing(error, times=99):
    state = {"n": 0}

    async def call(prompt):
        state["n"] += 1
        if state["n"] <= times:
            raise error("x")
        return "recovered"

    call.state = state
    return call


def test_first_provider_wins():
    assert asyncio.run(ask([("a", good), ("b", slow)], "hi", 1)) == ("a", "HI")


def test_retry_then_success():
    assert asyncio.run(ask([("a", failing(Retryable, 1))], "hi", 1)) == ("a", "recovered")


def test_fatal_is_not_retried():
    bad = failing(Fatal)
    assert asyncio.run(ask([("a", bad), ("b", good)], "hi", 1, attempts=3))[0] == "b"
    assert bad.state["n"] == 1


def test_slow_provider_leaves_time_for_fallback():
    start = time.perf_counter()
    assert asyncio.run(ask([("slow", slow), ("b", good)], "hi", 0.4)) == ("b", "HI")
    assert time.perf_counter() - start < 0.4


def test_all_failed_lists_errors_within_deadline():
    start = time.perf_counter()
    with pytest.raises(AllFailed) as info:
        asyncio.run(ask([("s", slow), ("r", failing(Retryable))], "hi", 0.3))
    assert time.perf_counter() - start < 0.6
    assert [n for n, _ in info.value.args[0]] == ["s", "s", "r", "r"]
