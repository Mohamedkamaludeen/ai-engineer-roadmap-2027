"""Bayes by formula and by simulation (task 02.p02)

The problem is described in assessments/coding/02-mathematics.md
"""
import random


def posterior(prior, sensitivity, false_positive_rate):
    raise NotImplementedError


def simulate(prior, sensitivity, false_positive_rate, n, seed=0):
    raise NotImplementedError


if __name__ == "__main__":
    for prior in (0.001, 0.01, 0.1, 0.5):
        print(f"prior={prior:<6} posterior={posterior(prior, 0.95, 0.05):.3f}")
