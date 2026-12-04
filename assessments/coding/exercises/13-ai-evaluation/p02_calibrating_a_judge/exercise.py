"""Calibrating a judge (task 13.p02)

The problem is described in assessments/coding/13-ai-evaluation.md
"""
def judge_report(human, judge):
    raise NotImplementedError


def corrected_pass_rate(observed, tpr, tnr):
    raise NotImplementedError


if __name__ == "__main__":
    human = [True] * 80 + [False] * 20
    lenient = [True] * 80 + [True] * 13 + [False] * 7
    report = judge_report(human, lenient)
    print(report)
    observed = sum(lenient) / len(lenient)
    print("observed pass rate:", observed, "| corrected:", round(corrected_pass_rate(observed, report["tpr"], report["tnr"]), 3))
