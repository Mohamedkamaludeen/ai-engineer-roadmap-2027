from exercise import LRUCache


def make(capacity=2, ttl=10):
    now = [0]
    return LRUCache(capacity, ttl, lambda: now[0]), now


def test_eviction_order():
    c, _ = make()
    c.put("a", 1)
    c.put("b", 2)
    assert c.get("a") == 1
    c.put("c", 3)
    assert c.get("b") is None and c.get("a") == 1 and c.get("c") == 3


def test_update_moves_to_end():
    c, _ = make()
    c.put("a", 1)
    c.put("b", 2)
    c.put("a", 9)
    c.put("c", 3)
    assert c.get("a") == 9 and c.get("b") is None


def test_expiry_is_not_extended_by_get():
    c, now = make()
    c.put("a", 1)
    now[0] = 9
    assert c.get("a") == 1
    now[0] = 10
    assert c.get("a") is None and len(c) == 0


def test_falsy_values():
    c, _ = make()
    c.put("zero", 0)
    assert c.get("zero") == 0
