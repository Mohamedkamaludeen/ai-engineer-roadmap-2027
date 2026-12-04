"""A two-layer network with hand-written gradients (task 05.p01)

The problem is described in assessments/coding/05-deep-learning.md
"""
import numpy as np


def init(d, h, c, seed=0):
    rng = np.random.default_rng(seed)
    return {"W1": rng.normal(0, 0.5, (d, h)), "b1": np.zeros(h),
            "W2": rng.normal(0, 0.5, (h, c)), "b2": np.zeros(c)}


def forward(params, X):
    raise NotImplementedError


def loss(params, X, y):
    raise NotImplementedError


def grads(params, X, y):
    raise NotImplementedError


if __name__ == "__main__":
    xs, ys = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float), np.array([0, 1, 1, 0])
    params = init(2, 8, 2, seed=3)
    print("start loss below 1.5:", loss(params, xs, ys) < 1.5)
    for step in range(2000):
        for name, g in grads(params, xs, ys).items():
            params[name] -= 0.5 * g
    print("final loss below 0.01:", loss(params, xs, ys) < 0.01)
    print("predictions:", forward(params, xs)[1].argmax(axis=1))
