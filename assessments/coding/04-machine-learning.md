# Practical tasks — Module 04: Machine Learning Fundamentals

Solutions and explanations: `assessments/answer-keys/coding/04-machine-learning.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Metrics from scratch

*Coding challenge · Beginner · Evaluation*

Folder: `assessments/coding/exercises/04-machine-learning/p01_metrics_from_scratch/`

**Problem**

Write `confusion(y_true, y_pred)` returning `(tp, fp, fn, tn)`, and `report(y_true, y_pred)` returning a dictionary with `accuracy`, `precision`, `recall` and `f1`, each rounded to 4 decimals. Labels are 0 and 1. Any metric with a zero denominator is 0.0.

**Input**

Two equal-length lists of 0 and 1.

**Constraints**

- No libraries
- Raise `ValueError` for empty or unequal inputs

**Starter code**

```python
def confusion(y_true, y_pred):
    raise NotImplementedError


def report(y_true, y_pred):
    raise NotImplementedError
```

**Demo program**

```python
truth = [1, 0, 1, 1, 0, 0, 0, 1, 0, 0]
model = [1, 0, 0, 1, 1, 0, 0, 1, 0, 0]
print(confusion(truth, model))
for name, value in report(truth, model).items():
    print(f"{name:10}{value:.4f}")
```

**Expected output of the demo**

```text
(3, 1, 1, 5)
accuracy  0.8000
precision 0.7500
recall    0.7500
f1        0.7500
```

**Edge cases**

- No predicted positives
- No actual positives
- Empty input

**Validation criteria**

- [ ] All tests pass
- [ ] You can define each metric in a sentence without a formula

## 2. Cost-based threshold

*Coding challenge · Intermediate · Evaluation*

Folder: `assessments/coding/exercises/04-machine-learning/p02_cost_based_threshold/`

**Problem**

Write `best_threshold(y_true, scores, cost_fp, cost_fn)`. Candidate thresholds are every distinct score plus 1.01. Predict positive when `score >= threshold`. Return `(threshold, total_cost)` with the lowest total cost. On ties return the highest threshold (fewest alerts).

**Input**

A list of labels (0 or 1), a list of scores in [0, 1], and two non-negative costs.

**Constraints**

- Standard library only
- O(n log n) or O(n × distinct scores) are both acceptable

**Starter code**

```python
def best_threshold(y_true, scores, cost_fp, cost_fn):
    raise NotImplementedError
```

**Demo program**

```python
labels = [0, 0, 0, 1, 0, 1, 0, 1, 1, 1]
scores = [0.05, 0.12, 0.2, 0.28, 0.33, 0.41, 0.55, 0.62, 0.8, 0.93]
for fp, fn in [(1, 1), (1, 10), (10, 1)]:
    threshold, cost = best_threshold(labels, scores, fp, fn)
    print(f"cost_fp={fp:<3} cost_fn={fn:<3} -> threshold={threshold} cost={cost}")
```

**Expected output of the demo**

```text
cost_fp=1   cost_fn=1   -> threshold=0.62 cost=2
cost_fp=1   cost_fn=10  -> threshold=0.28 cost=2
cost_fp=10  cost_fn=1   -> threshold=0.62 cost=2
```

**Edge cases**

- No positive labels
- Tied costs
- All scores identical

**Validation criteria**

- [ ] All tests pass
- [ ] You can compare the empirical threshold with the formula cost_fp / (cost_fp + cost_fn) and explain any difference

## 3. Leakage-free pipeline

*Coding challenge · Intermediate · The modelling workflow*

Needs: sklearn, pandas

Folder: `assessments/coding/exercises/04-machine-learning/p03_leakage_free/`

**Problem**

Write `build_model(numeric, categorical)` returning an unfitted scikit-learn `Pipeline` that imputes and scales numeric columns (median), imputes (most frequent) and one-hot encodes categorical columns while ignoring unknown categories, and ends in `LogisticRegression(max_iter=1000)` named `"model"`. Write `evaluate(pipeline, X, y)` returning the mean 5-fold ROC AUC rounded to 3 decimals with stratified, shuffled folds and random state 0.

**Input**

Lists of column names; a DataFrame X and a label Series y.

**Constraints**

- All preprocessing inside the pipeline
- Must predict for rows with missing numbers and unseen categories

**Starter code**

```python
def build_model(numeric, categorical):
    raise NotImplementedError


def evaluate(pipeline, X, y):
    raise NotImplementedError
```

**Demo program**

```python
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
```

**Expected output of the demo**

```text
['prepare', 'model']
AUC 0.894
handles unseen row: (1,)
```

**Edge cases**

- Missing numeric value at prediction time
- Category never seen in training
- Shuffled labels must score near 0.5, which is a useful leakage test

**Validation criteria**

- [ ] All tests pass
- [ ] No fit call outside the pipeline
- [ ] You can explain what the shuffled-label test proves

## 4. Regularisation and scale

*Output prediction · Intermediate · Generalisation*

Needs: sklearn, numpy

Folder: `assessments/coding/exercises/04-machine-learning/p04_regularisation/`

**Problem**

Predict which of the two penalties gives exact zeros, what happens to the coefficient of a rescaled feature, and whether the tree's predictions change.

**Program**

```python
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
```

**Validation criteria**

- [ ] Correct prediction for ridge, lasso and tree
- [ ] You can explain the last line in one sentence

## 5. The model that beats everyone

*Debugging exercise · Advanced · Evaluation*

Needs: sklearn, numpy

Folder: `assessments/coding/exercises/04-machine-learning/p05_the_model_that_beats/`

**Problem**

Labels here are pure random noise, so no model can do better than 50%. This evaluation reports about 80% accuracy. Find the leak and fix it.

**Program**

```python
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
```

**Validation criteria**

- [ ] Test passes
- [ ] You can name two other steps that cause the same leak

## 6. Learning curves and a prescription

*Implementation task · Intermediate · Generalisation*

**Problem**

On any tabular classification dataset, plot training and validation scores against training size for a depth-2 tree, an unlimited tree and a random forest. For each, write a diagnosis and the next action.

**Expected result**

Three plots with error bands, and a short table with model, diagnosis (bias, variance or good fit), evidence and next action.

**Validation criteria**

- [ ] Bands show variation across folds
- [ ] Each diagnosis cites the plot
- [ ] At least one conclusion about whether more data would help

## 7. Frame the problem

*Scenario · Intermediate · What machine learning is*

**Problem**

A clinic says: "Use AI to reduce no-shows." There are 80,000 past appointments with outcome, patient history, booking date and reminder logs. Frame the learning problem and say how it would reduce no-shows.

**Expected result**

A precise frame including unit, target, prediction moment, features, metric, baseline, action and risks.

**Validation criteria**

- [ ] Prediction moment stated
- [ ] Metric linked to capacity
- [ ] Simple baseline named
- [ ] Fairness or misuse risk addressed

## 8. LLM, embeddings or boosted trees?

*Design decision · Advanced · Classical ML and LLMs*

**Problem**

An insurer wants to triage claims into fast-track, normal and investigate. Each claim has 25 structured fields and a free-text description of 50–400 words. Volume is 9,000 a day. Decisions must be explainable to an auditor. Propose an architecture and the reasons for each component.

**Expected result**

A hybrid design with an explanation strategy, an evaluation plan and a fallback.

**Validation criteria**

- [ ] Clear role for each component
- [ ] Explainability strategy
- [ ] Baseline without text
- [ ] Failure path for extraction
