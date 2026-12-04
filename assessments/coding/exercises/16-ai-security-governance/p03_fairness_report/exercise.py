"""Fairness report (task 16.p03)

The problem is described in assessments/coding/16-ai-security-governance.md
"""
def fairness(rows, min_n=30):
    raise NotImplementedError


if __name__ == "__main__":
    def make(group, tp, fn, fp, tn):
        out = []
        for label, decision, n in ((1, 1, tp), (1, 0, fn), (0, 1, fp), (0, 0, tn)):
            out += [{"group": group, "label": label, "decision": decision}] * n
        return out

    report = fairness(make("north", 45, 5, 10, 40) + make("south", 30, 20, 6, 44) + make("islands", 2, 1, 0, 5))
    for name, metrics in report["groups"].items():
        print(f"{name:8}", metrics)
    print({k: v for k, v in report.items() if k != "groups"})
