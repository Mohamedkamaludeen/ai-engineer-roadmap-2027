"""The agent that sends twice (task 11.p05)

The problem is described in assessments/coding/11-ai-agents.md
"""
import json


class Runner:
    state = {"done": []}

    def __init__(self, store):
        self.store = store

    def run(self, task_id, steps):
        if "state" in self.store:
            self.state = json.loads(self.store["state"])
        for step in steps:
            if step in self.state["done"]:
                continue
            step()
            self.state["done"].append(step.__name__)
        self.store["state"] = json.dumps(self.state)
        return self.state["done"]
