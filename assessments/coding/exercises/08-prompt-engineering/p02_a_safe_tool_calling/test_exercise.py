from exercise import Tool, run

ORDERS = {"o1": ("ana", "shipped"), "o2": ("bob", "open")}


def status(user, order_id):
    owner, state = ORDERS[order_id]
    if owner != user:
        raise PermissionError("not your order")
    return {"state": state}


refunds = []
TOOLS = {
    "status": Tool(status, {"order_id": str}),
    "refund": Tool(lambda user, order_id: refunds.append(order_id), {"order_id": str}, confirm=True),
}


def scripted(*replies):
    seen = []

    def model(history):
        seen.append(list(history))
        return replies[min(len(seen), len(replies)) - 1]

    model.seen = seen
    return model


def call(name, **args):
    return {"tool_calls": [{"id": "c1", "name": name, "args": args}]}


def test_happy_path():
    model = scripted(call("status", order_id="o1"), {"text": "It shipped."})
    assert run(model, TOOLS, [], "ana") == {"status": "done", "text": "It shipped."}
    assert model.seen[1][-1] == {"role": "tool", "id": "c1", "content": '{"state": "shipped"}'}


def test_permission_uses_session_user():
    model = scripted(call("status", order_id="o2"), {"text": "no"})
    run(model, TOOLS, [], "ana")
    assert model.seen[1][-1]["content"] == "ERROR: PermissionError: not your order"


def test_model_cannot_inject_identity():
    model = scripted(call("status", order_id="o2", user="bob"), {"text": "no"})
    run(model, TOOLS, [], "ana")
    assert "unexpected arguments ['user']" in model.seen[1][-1]["content"]


def test_unknown_tool_and_wrong_type():
    model = scripted(call("drop_table"), call("status", order_id=5), {"text": "ok"})
    run(model, TOOLS, [], "ana")
    assert model.seen[1][-1]["content"].startswith("ERROR: unknown tool")
    assert model.seen[2][-1]["content"] == "ERROR: argument 'order_id' must be str"


def test_confirmation_blocks_execution():
    result = run(scripted(call("refund", order_id="o1")), TOOLS, [], "ana")
    assert result["status"] == "needs_confirmation" and refunds == []


def test_step_limit_and_no_mutation():
    messages = [{"role": "user", "content": "hi"}]
    assert run(scripted(call("status", order_id="o1")), TOOLS, messages, "ana", 3) == {"status": "max_steps"}
    assert messages == [{"role": "user", "content": "hi"}]
