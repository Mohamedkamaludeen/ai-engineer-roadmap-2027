from exercise import analyse

C = {
    "gateway": {"availability": 0.99, "replicas": 2},
    "db": {"availability": 0.999, "replicas": 1},
    "llm_a": {"availability": 0.99, "replicas": 1},
    "llm_b": {"availability": 0.98, "replicas": 1},
    "reranker": {"availability": 0.9, "replicas": 1},
}


def test_required_chain():
    r = analyse(C, {"f": ["gateway", "db"]})
    assert r["f"] == {"availability": 0.9989, "single_points": ["db"]}


def test_fallback_group_is_not_a_single_point():
    r = analyse(C, {"f": [("any", ["llm_a", "llm_b"])]})
    assert r["f"] == {"availability": 0.9998, "single_points": []}


def test_optional_components_do_not_count():
    assert analyse(C, {"f": ["db", ("optional", "reranker")]})["f"]["availability"] == 0.999


def test_group_of_one_is_required():
    assert analyse(C, {"f": [("any", ["llm_a"])]})["f"]["single_points"] == ["llm_a"]


def test_shared_points():
    r = analyse(C, {"x": ["db", "llm_a"], "y": ["gateway", "db"]})
    assert r["_shared"] == ["db"]
