from exercise import replicas, simulate


def test_replicas_worked_example():
    assert replicas(12, 6, 16) == 8
    assert replicas(10, 5, 50, target=1.0, spare=0) == 1


def test_no_waiting_when_capacity_is_enough():
    assert simulate([0, 1, 2], 1, 1, 10) == {"served": 3, "rejected": 0, "max_wait": 0.0, "p95_latency": 1.0}


def test_queue_builds_up():
    assert simulate([0, 0, 0], 2, 1, 10) == {"served": 3, "rejected": 0, "max_wait": 4, "p95_latency": 6}


def test_admission_control():
    r = simulate([0, 0, 0, 0], 2, 1, 1)
    assert (r["served"], r["rejected"], r["max_wait"]) == (2, 2, 2)


def test_no_queue_allowed():
    r = simulate([0, 1, 2], 2, 1, 0)
    assert (r["served"], r["rejected"]) == (2, 1)


def test_empty():
    assert simulate([], 1, 1, 1) == {"served": 0, "rejected": 0, "max_wait": 0.0, "p95_latency": 0.0}
