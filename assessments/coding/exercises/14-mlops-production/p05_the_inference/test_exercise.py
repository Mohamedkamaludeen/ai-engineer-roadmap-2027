import time
from concurrent.futures import ThreadPoolExecutor

import exercise
from fastapi.testclient import TestClient


def wait_ready(client):
    for _ in range(50):
        if client.get("/ready").status_code == 200:
            return
        time.sleep(0.02)
    raise AssertionError("never ready")


def test_not_ready_while_loading():
    exercise.state["model"] = None
    with TestClient(exercise.app) as client:
        assert client.get("/ready").status_code == 503
        wait_ready(client)


def test_parallel_requests_do_not_mix():
    with TestClient(exercise.app) as client:
        wait_ready(client)
        with ThreadPoolExecutor(6) as pool:
            texts = [f"user{i}" for i in range(6)]
            answers = list(pool.map(lambda t: client.post("/predict", json={"text": t}).json()["result"], texts))
    assert answers == [t.upper() for t in texts]


def test_version_is_returned():
    with TestClient(exercise.app) as client:
        wait_ready(client)
        assert client.post("/predict", json={"text": "a"}).json()["model_version"] == "demo-1"
