"""Sampling: temperature, top-k and top-p (task 07.p01)

The problem is described in assessments/coding/07-generative-ai-llms.md
"""
import math


def distribution(logits, temperature=1.0, top_k=None, top_p=None):
    raise NotImplementedError


def sample(probs, rng):
    raise NotImplementedError


if __name__ == "__main__":
    logits = [2.0, 1.5, 0.5, -1.0]
    show = lambda p: [round(x, 3) for x in p]
    print("t=0.2     ", show(distribution(logits, 0.2)))
    print("t=1.0     ", show(distribution(logits)))
    print("t=2.0     ", show(distribution(logits, 2.0)))
    print("top_k=2   ", show(distribution(logits, top_k=2)))
    print("top_p=0.6 ", show(distribution(logits, top_p=0.6)))
