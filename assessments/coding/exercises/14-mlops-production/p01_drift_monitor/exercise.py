"""Drift monitor with PSI (task 14.p01)

The problem is described in assessments/coding/14-mlops-production.md
"""
import math
from bisect import bisect_right


def bin_edges(reference, bins=10):
    raise NotImplementedError


def psi(reference, current, edges):
    raise NotImplementedError


def monitor(reference, current, bins=10, warn=0.1, alert=0.25, min_n=100):
    raise NotImplementedError


if __name__ == "__main__":
    import random
    rng = random.Random(7)
    reference = {"amount": [rng.lognormvariate(3, 0.5) for _ in range(4000)], "age": [rng.gauss(40, 10) for _ in range(4000)],
                 "items": [rng.randint(1, 6) for _ in range(4000)]}
    current = {"amount": [rng.lognormvariate(3, 0.5) * 1.15 for _ in range(2000)], "age": [rng.gauss(40, 10) for _ in range(2000)],
               "items": [rng.randint(3, 9) for _ in range(2000)]}
    for feature, result in monitor(reference, current).items():
        print(f"{feature:8} {result['status']}")
