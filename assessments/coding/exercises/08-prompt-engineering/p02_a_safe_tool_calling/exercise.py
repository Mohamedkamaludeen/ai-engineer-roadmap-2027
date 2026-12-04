"""A safe tool-calling loop (task 08.p02)

The problem is described in assessments/coding/08-prompt-engineering.md
"""
from dataclasses import dataclass
from typing import Callable


@dataclass
class Tool:
    func: Callable
    params: dict
    confirm: bool = False


def run(model, tools, messages, user, max_steps=5):
    raise NotImplementedError


if __name__ == "__main__":
    stock = {"keyboard": 4, "monitor": 0}
    tools = {
        "check_stock": Tool(lambda user, item: {"item": item, "units": stock[item]}, {"item": str}),
        "place_order": Tool(lambda user, item, units: {"ok": True}, {"item": str, "units": int}, confirm=True),
    }
    script = iter([
        {"tool_calls": [{"id": "1", "name": "check_stock", "args": {"item": "keybord"}}]},
        {"tool_calls": [{"id": "2", "name": "check_stock", "args": {"item": "keyboard"}}]},
        {"tool_calls": [{"id": "3", "name": "place_order", "args": {"item": "keyboard", "units": 2}}]},
    ])

    def model(history):
        if history and history[-1]["role"] == "tool":
            print("tool said:", history[-1]["content"])
        return next(script)

    print(run(model, tools, [{"role": "user", "content": "Order two keyboards"}], user="ana"))
