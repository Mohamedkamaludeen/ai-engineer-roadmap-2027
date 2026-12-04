"""The confidence interval that was too narrow (task 02.p05)

The problem is described in assessments/coding/02-mathematics.md
"""
import random


def diff_interval(a, b, rounds=20):
    """a and b are lists of 0/1 correctness for the same examples."""
    diffs = []
    n = len(a)
    for _ in range(rounds):
        sa = random.choices(a, k=n * 10)
        sb = random.choices(b, k=n * 10)
        diffs.append(sum(sb) / len(sb) - sum(sa) / len(sa))
    diffs.sort()
    return diffs[0], diffs[-1]


if __name__ == "__main__":
    a = [1] * 78 + [0] * 22
    b = [1] * 80 + [0] * 20
    print(diff_interval(a, b))
