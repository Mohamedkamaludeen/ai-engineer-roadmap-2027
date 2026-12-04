"""Order a pipeline and find cycles (task 19.p03)

The problem is described in assessments/coding/19-interview-preparation.md
"""
def plan(tasks):
    raise NotImplementedError


if __name__ == "__main__":
    pipeline = {
        "embed": ["chunk"], "chunk": ["parse"], "parse": ["download"], "permissions": ["download"],
        "index": ["embed", "permissions"], "evaluate": ["index", "test set"],
    }
    for number, stage in enumerate(plan(pipeline), start=1):
        print(number, stage)
    try:
        plan({"plan": ["review"], "review": ["plan"], "start": []})
    except ValueError as exc:
        print(exc)
