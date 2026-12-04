"""How precise is a pass rate? (task 13.p04)

The problem is described in assessments/coding/13-ai-evaluation.md
"""
import math


def interval(p, n):
    half = 1.96 * math.sqrt(p * (1 - p) / n)
    return round(p - half, 3), round(p + half, 3)


for n in (50, 200, 800):
    print(n, interval(0.85, n))

a = [1] * 85 + [0] * 15
b = [1] * 85 + [0] * 10 + [1] * 5
wins = sum(y > x for x, y in zip(a, b))
losses = sum(x > y for x, y in zip(a, b))
print("A", sum(a) / 100, "B", sum(b) / 100, "| B wins", wins, "loses", losses)
print("chance of 5:0 or 0:5 by luck:", 2 * 0.5**5)
print("repetitions needed to halve the interval:", (2) ** 2, "times the data")
