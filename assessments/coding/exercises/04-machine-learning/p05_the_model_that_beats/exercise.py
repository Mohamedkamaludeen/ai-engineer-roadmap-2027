"""The model that beats everyone (task 04.p05)

The problem is described in assessments/coding/04-machine-learning.md
"""
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score


def evaluate():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(100, 5000))
    y = rng.integers(0, 2, size=100)
    X_best = SelectKBest(f_classif, k=20).fit_transform(X, y)
    return float(cross_val_score(LogisticRegression(), X_best, y, cv=5).mean())


if __name__ == "__main__":
    print(round(evaluate(), 2))
