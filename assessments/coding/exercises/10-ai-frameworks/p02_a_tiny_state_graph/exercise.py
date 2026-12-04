"""A tiny state graph with checkpoints (task 10.p02)

The problem is described in assessments/coding/10-ai-frameworks.md
"""
class Graph:
    def __init__(self):
        raise NotImplementedError


if __name__ == "__main__":
    graph, store = Graph(), {}
    graph.add("classify", lambda s: {"log": ["classify"], "risky": "refund" in s["request"]})
    graph.add("act", lambda s: {"log": ["act"], "result": f"completed: {s['request']}"})
    graph.branch("classify", lambda s: "act" if s["risky"] else "END")
    graph.edge("act", "END")

    status, state = graph.run({"request": "refund order 7", "log": []}, "classify", "t1", store, interrupt=("act",))
    print(status, state["log"], "| saved at node:", store["t1"][0])
    status, state = graph.resume("t1", store, {"request": "refund order 7 (approved by Sam)"})
    print(status, state["log"], "|", state["result"])
