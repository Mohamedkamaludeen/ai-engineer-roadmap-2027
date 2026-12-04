"""Leakage-free pipeline (task 04.p03)

The problem is described in assessments/coding/04-machine-learning.md
"""
def build_model(numeric, categorical):
    raise NotImplementedError


def evaluate(pipeline, X, y):
    raise NotImplementedError


if __name__ == "__main__":
    import numpy as np
    import pandas as pd

    X = pd.DataFrame({"age": [25, 47, 35, 52, 23, 41, 38, 60, 29, 55] * 10,
                      "plan": ["free", "pro", "free", "pro", "free", "pro", "free", "pro", "free", "free"] * 10})
    y = pd.Series([0, 1, 0, 1, 0, 1, 0, 1, 1, 0] * 10)
    model = build_model(["age"], ["plan"])
    print([name for name, _ in model.steps])
    print("AUC", evaluate(model, X, y))
    new = pd.DataFrame({"age": [np.nan], "plan": ["enterprise"]})
    print("handles unseen row:", model.fit(X, y).predict(new).shape)
