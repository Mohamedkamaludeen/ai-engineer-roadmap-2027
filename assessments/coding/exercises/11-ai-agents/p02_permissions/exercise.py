"""Permissions, approvals and taint (task 11.p02)

The problem is described in assessments/coding/11-ai-agents.md
"""
def approval_key(tool, args):
    raise NotImplementedError


class Gate:
    def __init__(self, policies):
        raise NotImplementedError

    def check(self, tool, args, context):
        raise NotImplementedError


if __name__ == "__main__":
    gate = Gate({
        "search": {"risk": "read", "limit": None, "allow": None},
        "refund": {"risk": "write", "limit": 50, "allow": None},
        "post": {"risk": "external", "limit": None, "allow": {"status-page"}},
    })
    session = {"tainted": False, "approved": set(), "user_tools": {"search", "refund", "post"}}
    print(gate.check("refund", {"amount": 20}, session))
    session["tainted"] = True
    print("-- the agent has now read an external web page --")
    print(gate.check("refund", {"amount": 20}, session))
    print(gate.check("post", {"target": "pastebin"}, session))
    session["approved"].add(approval_key("refund", {"amount": 20}))
    print(gate.check("refund", {"amount": 20}, session))
