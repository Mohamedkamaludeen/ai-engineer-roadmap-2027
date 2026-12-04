from exercise import review

GOOD = {"type": "api", "public": True, "auth": True, "replicas": 3, "identity": "managed", "alerts": True}


def test_clean_component():
    assert review({"components": {"api": GOOD}}) == []


def test_public_database():
    found = review({"components": {"db": {"type": "database", "public": True, "auth": True, "encrypted": True, "backup": True, "alerts": True}}})
    assert found == [("high", "db", "data store is public")]


def test_sorting_and_several_findings():
    found = review({"components": {
        "worker": {"type": "worker", "identity": "key"},
        "api": {"type": "api", "public": True, "alerts": True, "replicas": 2},
        "llm": {"type": "model", "identity": "managed", "alerts": True},
    }})
    assert found == [
        ("high", "api", "public without authentication"),
        ("medium", "llm", "no token limit"),
        ("medium", "worker", "uses a long-lived key"),
        ("low", "worker", "no alerts"),
    ]


def test_missing_values_are_unsafe_by_default():
    messages = [m for _, _, m in review({"components": {"s": {"type": "storage"}}})]
    assert messages == ["not encrypted", "no alerts"]
