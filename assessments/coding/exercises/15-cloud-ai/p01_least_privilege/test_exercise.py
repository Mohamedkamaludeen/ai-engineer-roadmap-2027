from exercise import findings, is_allowed

P = {
    "app": [
        {"effect": "Allow", "actions": ["model:Invoke"], "resources": ["model/small-*"]},
        {"effect": "Allow", "actions": ["storage:Get", "storage:List"], "resources": ["docs/tenant-a/*"]},
    ],
    "guard": [{"effect": "Deny", "actions": ["*"], "resources": ["docs/*/secret/*"]}],
}


def test_allow_and_default_deny():
    assert is_allowed(P, "model:Invoke", "model/small-1")
    assert not is_allowed(P, "model:Invoke", "model/large-1")
    assert not is_allowed(P, "storage:Put", "docs/tenant-a/x.pdf")


def test_tenant_boundary():
    assert is_allowed(P, "storage:Get", "docs/tenant-a/x.pdf")
    assert not is_allowed(P, "storage:Get", "docs/tenant-b/x.pdf")


def test_deny_wins():
    assert not is_allowed(P, "storage:Get", "docs/tenant-a/secret/x.pdf")


def test_special_characters_are_literal():
    policy = {"p": [{"effect": "Allow", "actions": ["a:b"], "resources": ["file.txt"]}]}
    assert is_allowed(policy, "a:b", "file.txt") and not is_allowed(policy, "a:b", "fileXtxt")


def test_findings():
    assert findings(P) == []
    bad = {"x": [{"effect": "Allow", "actions": ["s3:*", "*"], "resources": ["*"]}]}
    assert findings(bad) == ["x: wildcard action", "x: wildcard resource"]


def test_no_policies():
    assert not is_allowed({}, "a", "b")
