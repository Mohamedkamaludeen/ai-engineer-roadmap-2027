"""A release gate (task 13.p03)

The problem is described in assessments/coding/13-ai-evaluation.md
"""
def gate(baseline, candidate, rules):
    raise NotImplementedError


if __name__ == "__main__":
    rules = {"max_drop": 0.02, "max_slice_drop": 0.10, "min_slice_n": 3, "max_latency_increase": 0.10}
    row = lambda p, s, c=False, l=2.0: {"passes": [bool(x) for x in p], "slice": s, "critical": c, "latency": l}
    old = {"faq-1": row([1, 1, 1], "faq"), "faq-2": row([0, 0, 1], "faq"), "faq-3": row([0, 1, 0], "faq"),
           "ref-1": row([1, 1, 1], "refund", True), "ref-2": row([1, 1, 1], "refund"), "ref-3": row([1, 1, 1], "refund")}
    new = {"faq-1": row([1, 1, 1], "faq"), "faq-2": row([1, 1, 1], "faq"), "faq-3": row([1, 1, 1], "faq"),
           "ref-1": row([1, 0, 1], "refund", True), "ref-2": row([1, 1, 0], "refund"), "ref-3": row([1, 1, 1], "refund")}
    result = gate(old, new, rules)
    print("ok:", result["ok"], "overall:", result["overall"])
    for reason in result["reasons"]:
        print(" -", reason)
    print("worse:", result["worse"], "better:", result["better"])
