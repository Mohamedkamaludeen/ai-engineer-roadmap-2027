import asyncio

from exercise import TransientError, gather_limited


def test_order_is_preserved():
    async def make(value, delay):
        await asyncio.sleep(delay)
        return value

    funcs = [lambda v=v: make(v, 0.02 - v * 0.005) for v in range(4)]
    assert asyncio.run(gather_limited(funcs, 4)) == [0, 1, 2, 3]


def test_limit_is_never_exceeded():
    active = peak = 0

    async def work():
        nonlocal active, peak
        active += 1
        peak = max(peak, active)
        await asyncio.sleep(0.005)
        active -= 1

    asyncio.run(gather_limited([work] * 12, 3))
    assert peak == 3


def test_transient_errors_are_retried():
    calls = 0

    async def flaky():
        nonlocal calls
        calls += 1
        if calls < 3:
            raise TransientError("busy")
        return "ok"

    assert asyncio.run(gather_limited([flaky], 1, retries=2)) == ["ok"]
    assert calls == 3


def test_exhausted_retries_return_the_exception():
    async def bad():
        raise TransientError("down")

    result = asyncio.run(gather_limited([bad], 1, retries=1))
    assert isinstance(result[0], TransientError)


def test_other_errors_are_not_retried():
    calls = 0

    async def broken():
        nonlocal calls
        calls += 1
        raise ValueError("bad input")

    result = asyncio.run(gather_limited([broken], 1, retries=5))
    assert isinstance(result[0], ValueError) and calls == 1


def test_empty_list():
    assert asyncio.run(gather_limited([], 2)) == []
