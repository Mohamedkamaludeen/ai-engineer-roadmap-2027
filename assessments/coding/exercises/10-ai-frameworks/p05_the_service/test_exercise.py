import exercise
from fastapi.testclient import TestClient


def test_model_is_loaded_once():
    exercise.LOADS.clear()
    with TestClient(exercise.app) as client:
        for _ in range(3):
            assert client.post("/classify", json={"texts": ["a", "bb"]}).json() == {"labels": [1, 0], "share": 0.5}
    assert len(exercise.LOADS) == 1


def test_validation():
    with TestClient(exercise.app) as client:
        assert client.post("/classify", json={"texts": []}).status_code == 422
        assert client.post("/classify", json={}).status_code == 422
        assert client.post("/classify", json={"texts": ["x"] * 101}).status_code == 422
