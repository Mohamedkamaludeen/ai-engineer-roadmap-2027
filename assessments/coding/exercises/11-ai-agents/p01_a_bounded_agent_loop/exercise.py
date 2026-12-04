"""A bounded agent loop (task 11.p01)

The problem is described in assessments/coding/11-ai-agents.md
"""
def run_agent(model, tools, goal, max_steps=8, max_cost=1.0, max_repeats=2):
    raise NotImplementedError


if __name__ == "__main__":
    inventory = {"A1": 3, "B2": 0}

    def stock(sku):
        return inventory[sku]

    def policy(history):
        last = history[-1].get("observation") if len(history) > 1 else None
        if last is None:
            return {"action": "stock", "args": {"sku": "a1"}, "cost": 0.01}
        if isinstance(last, str) and last.startswith("ERROR"):
            return {"action": "stock", "args": {"sku": "A1"}, "cost": 0.01}
        return {"final": f"{last} units of A1 available", "cost": 0.01}

    result = run_agent(policy, {"stock": stock}, "How many A1 do we have?")
    for entry in result["history"]:
        print(entry)
    print(result["status"], "|", result["answer"], "|", result["steps"], "steps | cost", result["cost"])
