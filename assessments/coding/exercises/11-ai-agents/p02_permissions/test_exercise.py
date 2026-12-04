from exercise import Gate, approval_key

GATE = Gate({
    "read_mail": {"risk": "read", "limit": None, "allow": None},
    "send_mail": {"risk": "external", "limit": None, "allow": {"team@corp.example"}},
    "refund": {"risk": "write", "limit": 50, "allow": None},
})


def ctx(tainted=False, approved=(), tools=("read_mail", "send_mail", "refund")):
    return {"tainted": tainted, "approved": set(approved), "user_tools": set(tools)}


def test_normal_use():
    assert GATE.check("read_mail", {}, ctx(tainted=True))[0] == "allow"
    assert GATE.check("send_mail", {"target": "team@corp.example"}, ctx())[0] == "allow"
    assert GATE.check("refund", {"amount": 50}, ctx())[0] == "allow"


def test_denials():
    assert GATE.check("drop", {}, ctx()) == ("deny", "unknown tool")
    assert GATE.check("refund", {"amount": 1}, ctx(tools=())) == ("deny", "user lacks permission")
    assert GATE.check("send_mail", {"target": "evil@x.example"}, ctx())[0] == "deny"


def test_taint_requires_approval():
    assert GATE.check("send_mail", {"target": "team@corp.example"}, ctx(tainted=True))[0] == "approve"
    assert GATE.check("refund", {"amount": 5}, ctx(tainted=True))[0] == "approve"


def test_approval_is_bound_to_the_exact_arguments():
    key = approval_key("refund", {"amount": 80, "order": "1"})
    assert GATE.check("refund", {"order": "1", "amount": 80}, ctx(approved=[key])) == ("allow", "approved")
    assert GATE.check("refund", {"order": "1", "amount": 800}, ctx(approved=[key]))[0] == "approve"


def test_approval_cannot_override_deny():
    args = {"target": "evil@x.example"}
    assert GATE.check("send_mail", args, ctx(approved=[approval_key("send_mail", args)]))[0] == "deny"
