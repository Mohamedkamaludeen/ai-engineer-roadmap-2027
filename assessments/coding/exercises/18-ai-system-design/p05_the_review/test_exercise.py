import pytest
from exercise import build_request

GROUPS = {"ana": ["hr"], "bob": ["all"], "eve": []}
S = lambda user, tenant="t1": {"tenant": tenant, "user": user, "groups_at_login": ["hr"]}
Q = {"question": "x"}


def test_tenant_comes_from_the_session():
    assert build_request({**Q, "tenant_id": "t2"}, S("ana"), GROUPS.get)["filter"]["tenant"] == "t1"


def test_current_groups_are_used_and_never_wildcard():
    assert build_request(Q, S("eve"), GROUPS.get)["filter"]["groups"] == []


def test_cache_scope():
    key = lambda user, tenant="t1": build_request(Q, S(user, tenant), GROUPS.get)["cache_key"]
    assert key("ana") != key("bob") and key("ana") != key("ana", "t2")


def test_model_is_restricted():
    with pytest.raises(ValueError):
        build_request({**Q, "model": "huge-expensive"}, S("ana"), GROUPS.get)
