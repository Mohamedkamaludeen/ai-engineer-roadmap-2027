"""Regularisation and scale (task 04.p04)

The problem is described in assessments/coding/04-machine-learning.md
"""
import numpy as np
from sklearn.linear_model import Lasso, Ridge
from sklearn.tree import DecisionTreeRegressor

rng = np.random.default_rng(0)
X = rng.normal(size=(200, 4))
y = 3 * X[:, 0] - 2 * X[:, 1] + rng.normal(scale=0.5, size=200)

print("ridge zeros:", int((Ridge(alpha=10).fit(X, y).coef_ == 0).sum()))
print("lasso zeros:", int((Lasso(alpha=0.3).fit(X, y).coef_ == 0).sum()))

scaled = X.copy()
scaled[:, 0] *= 1000
tree_a = DecisionTreeRegressor(max_depth=3, random_state=0).fit(X, y).predict(X)
tree_b = DecisionTreeRegressor(max_depth=3, random_state=0).fit(scaled, y).predict(scaled)
print("tree unchanged:", bool(np.allclose(tree_a, tree_b)))

small = X.copy()
small[:, 0] /= 1000
print("lasso keeps shrunken feature:", bool(Lasso(alpha=0.3).fit(small, y).coef_[0] != 0))
