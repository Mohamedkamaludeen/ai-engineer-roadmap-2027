from exercise import ResponseCache

BASE = {"prompt": "hi", "tenant": "a", "model": "m1"}


def test_hit_for_identical_request():
    cache = ResponseCache()
    cache.put(BASE, "x")
    assert cache.get(dict(reversed(list(BASE.items())))) == "x"


def test_no_leak_between_tenants_models_or_prompt_versions():
    cache = ResponseCache()
    cache.put(BASE, "x")
    for change in ({"tenant": "b"}, {"model": "m2"}, {"prompt_version": "v2"}, {"user": "u9"}):
        assert cache.get({**BASE, **change}) is None


def test_expiry():
    now = [0.0]
    cache = ResponseCache(ttl=10, clock=lambda: now[0])
    cache.put(BASE, "x")
    now[0] = 11
    assert cache.get(BASE) is None
