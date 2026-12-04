import pytest
from exercise import Runner


def make(log, crash=None):
    def collect(idempotency_key=None):
        log.append("collect")

    def send(idempotency_key=None):
        log.append("send")

    def report(idempotency_key=None):
        if crash and crash.pop():
            raise RuntimeError("crash")
        log.append("report")

    return [collect, send, report]


def test_resume_does_not_repeat():
    log, store = [], {}
    with pytest.raises(RuntimeError):
        Runner(store).run("t1", make(log, [True]))
    Runner(store).run("t1", make(log))
    assert log == ["collect", "send", "report"]


def test_tasks_are_isolated():
    log, store = [], {}
    Runner(store).run("t1", make(log))
    Runner(store).run("t2", make(log))
    assert log.count("send") == 2


def test_keys_are_stable_per_task_and_step():
    keys, store = [], {}

    def send(idempotency_key):
        keys.append(idempotency_key)

    Runner(store).run("t1", [send])
    Runner({}).run("t1", [send])
    assert len(set(keys)) == 1
