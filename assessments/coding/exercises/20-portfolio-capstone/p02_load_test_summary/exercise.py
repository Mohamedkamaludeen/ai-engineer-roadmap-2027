"""Load test summary (task 20.p02)

The problem is described in assessments/coding/20-portfolio-capstone.md
"""
import math


def summarise(samples):
    raise NotImplementedError


def max_load(rows, p95_limit, error_limit):
    raise NotImplementedError


if __name__ == "__main__":
    import random
    rng = random.Random(4)
    samples = []
    for load, base in [(5, 1.1), (10, 1.2), (20, 1.6), (30, 6.0)]:
        for _ in range(200):
            samples.append((load, base * rng.uniform(0.8, 1.6), rng.random() > (0.0 if load < 30 else 0.08)))
    rows = summarise(samples)
    for row in rows:
        print(row)
    print("supported load for p95 <= 3 s and errors <= 1%:", max_load(rows, 3.0, 0.01))
