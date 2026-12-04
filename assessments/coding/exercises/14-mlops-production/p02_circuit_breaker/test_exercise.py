import pytest
from exercise import Breaker, Open


class Clock:
    now = 0.0

    def __call__(self):
        return self.now


def fail():
    raise ConnectionError("down")


def make():
    clock = Clock()
    return Breaker(threshold=2, window=4, cooldown=10, slow=3, clock=clock), clock


def trip(b):
    for f in (lambda: (1, 1), lambda: (1, 1), fail, fail):
        try:
            b.call(f)
        except ConnectionError:
            pass


def test_stays_closed_below_threshold():
    b, _ = make()
    assert [b.call(lambda: ("ok", 1)) for _ in range(10)] == ["ok"] * 10 and b.state == "closed"


def test_opens_and_blocks_without_calling():
    b, _ = make()
    trip(b)
    ran = []
    assert b.state == "open"
    with pytest.raises(Open):
        b.call(lambda: ran.append(1))
    assert ran == []


def test_slowness_counts_as_failure_but_returns():
    b, _ = make()
    assert [b.call(lambda: ("late", 9)) for _ in range(4)] == ["late"] * 4
    assert b.state == "open"


def test_half_open_success_closes():
    b, clock = make()
    trip(b)
    clock.now = 10
    assert b.state == "half-open" and b.call(lambda: ("ok", 1)) == "ok" and b.state == "closed"


def test_half_open_failure_reopens():
    b, clock = make()
    trip(b)
    clock.now = 10
    with pytest.raises(ConnectionError):
        b.call(fail)
    assert b.state == "open"
    clock.now = 19
    assert b.state == "open"
    clock.now = 20
    assert b.state == "half-open"


def test_needs_a_full_window():
    b, _ = make()
    for _ in range(3):
        with pytest.raises(ConnectionError):
            b.call(fail)
    assert b.state == "closed"
