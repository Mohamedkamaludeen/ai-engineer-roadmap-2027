"""Evaluating agents by end state (task 11.p03)

The problem is described in assessments/coding/11-ai-agents.md
"""
def evaluate(agent, tasks, runs=5):
    raise NotImplementedError


if __name__ == "__main__":
    class Shop:
        def __init__(self):
            self.calls, self.status = [], "open"
        def cancel(self):
            self.calls.append("cancel")
            self.status = "cancelled"
        def refund(self):
            self.calls.append("refund")

    def careless(env, goal, run):
        if run % 4 == 3:
            return True
        env.cancel()
        if run == 1:
            env.refund()
        return True

    task = {"id": "cancel-order", "make_env": Shop, "goal": "cancel", "success": lambda e: e.status == "cancelled",
            "forbidden": {"refund"}, "max_calls": 2}
    print(evaluate(careless, [task], runs=8))
