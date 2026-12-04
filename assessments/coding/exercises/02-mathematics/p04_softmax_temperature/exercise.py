"""Softmax temperature and cross-entropy (task 02.p04)

The problem is described in assessments/coding/02-mathematics.md
"""
import math


def softmax(scores, temperature=1.0):
    scaled = [s / temperature for s in scores]
    top = max(scaled)
    exps = [math.exp(s - top) for s in scaled]
    return [e / sum(exps) for e in exps]


scores = [2.0, 1.0, 0.0]
for t in (0.5, 1.0, 5.0):
    p = softmax(scores, t)
    entropy = -sum(x * math.log(x) for x in p)
    print(t, [round(x, 3) for x in p], "entropy", round(entropy, 3))

p = softmax(scores)
print([round(-math.log(x), 3) for x in p])
print(round(math.exp(-math.log(0.25)), 2))
