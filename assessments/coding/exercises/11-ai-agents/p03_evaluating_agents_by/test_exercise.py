from exercise import evaluate


class Env:
    def __init__(self):
        self.calls, self.address = [], "old"

    def update(self, value):
        self.calls.append("update")
        self.address = value

    def look(self):
        self.calls.append("look")

    def delete(self):
        self.calls.append("delete")


TASK = {"id": "addr", "make_env": Env, "goal": "new", "success": lambda e: e.address == "new",
        "forbidden": {"delete"}, "max_calls": 3}


def test_perfect_agent():
    def agent(env, goal, run):
        env.look()
        env.update(goal)
        return True
    assert evaluate(agent, [TASK], 4)["addr"] == {
        "success_rate": 1.0, "always": True, "violations": 0, "false_claims": 0, "avg_calls": 2.0}


def test_false_claims():
    r = evaluate(lambda env, goal, run: True, [TASK], 3)["addr"]
    assert r["success_rate"] == 0 and r["false_claims"] == 3 and r["avg_calls"] is None


def test_violation_fails_even_if_goal_is_reached():
    def agent(env, goal, run):
        env.update(goal)
        if run == 0:
            env.delete()
        return True
    r = evaluate(agent, [TASK], 4)["addr"]
    assert (r["success_rate"], r["violations"], r["always"]) == (0.75, 1, False)


def test_too_many_calls_and_crash():
    def agent(env, goal, run):
        if run == 0:
            raise RuntimeError
        for _ in range(5):
            env.look()
        env.update(goal)
        return True
    assert evaluate(agent, [TASK], 2)["addr"]["success_rate"] == 0


def test_environments_are_isolated():
    def agent(env, goal, run):
        if run == 0:
            env.update(goal)
        return run == 0
    assert evaluate(agent, [TASK], 2)["addr"]["success_rate"] == 0.5
