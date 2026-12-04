from exercise import run_agent

TOOLS = {"add": lambda a, b: a + b, "boom": lambda: 1 / 0}


def scripted(*decisions):
    it = iter(decisions)
    last = decisions[-1]
    return lambda history: next(it, last)


def test_finishes():
    r = run_agent(scripted({"action": "add", "args": {"a": 2, "b": 3}, "cost": 0.1}, {"final": "5", "cost": 0.1}), TOOLS, "g")
    assert (r["status"], r["answer"], r["steps"], r["cost"]) == ("done", "5", 1, 0.2)
    assert r["history"][1]["observation"] == 5


def test_errors_become_observations():
    r = run_agent(scripted({"action": "boom"}, {"action": "nope"}, {"final": "x"}), TOOLS, "g")
    assert r["history"][1]["observation"].startswith("ERROR ZeroDivisionError")
    assert "unknown tool 'nope'" in r["history"][2]["observation"]


def test_stuck_detection_ignores_argument_order():
    r = run_agent(scripted({"action": "add", "args": {"a": 1, "b": 2}}, {"action": "add", "args": {"b": 2, "a": 1}},
                           {"action": "add", "args": {"a": 1, "b": 2}}), TOOLS, "g", max_repeats=2)
    assert r["status"] == "stuck" and r["steps"] == 2


def test_step_limit():
    n = iter(range(1000))
    r = run_agent(lambda h: {"action": "add", "args": {"a": next(n), "b": 0}}, TOOLS, "g", max_steps=4)
    assert r["status"] == "max_steps" and r["steps"] == 4


def test_cost_limit_stops_before_the_tool_runs():
    calls = []
    r = run_agent(lambda h: {"action": "t", "cost": 0.6}, {"t": lambda: calls.append(1)}, "g", max_cost=1.0)
    assert r["status"] == "max_cost" and len(calls) == 1


def test_final_answer_counts_even_at_the_limit():
    r = run_agent(scripted({"final": "ok", "cost": 5}), TOOLS, "g", max_cost=1)
    assert r["status"] == "done"
