# Solutions — Module 04: Machine Learning Fundamentals

## 1. Metrics from scratch

*Coding challenge*

**Reference solution**

```python
def confusion(y_true, y_pred):
    if not y_true or len(y_true) != len(y_pred):
        raise ValueError("inputs must be non-empty and equally long")
    pairs = list(zip(y_true, y_pred))
    return (
        pairs.count((1, 1)),
        pairs.count((0, 1)),
        pairs.count((1, 0)),
        pairs.count((0, 0)),
    )


def report(y_true, y_pred):
    tp, fp, fn, tn = confusion(y_true, y_pred)

    def ratio(a, b):
        return a / b if b else 0.0

    precision, recall = ratio(tp, tp + fp), ratio(tp, tp + fn)
    values = {
        "accuracy": ratio(tp + tn, tp + fp + fn + tn),
        "precision": precision,
        "recall": recall,
        "f1": ratio(2 * precision * recall, precision + recall),
    }
    return {name: round(value, 4) for name, value in values.items()}
```

**Explanation**

Precision divides by what you predicted, recall by what is true. The always-negative test shows why accuracy is useless under imbalance: 99% accuracy with zero recall.

## 2. Cost-based threshold

*Coding challenge*

**Reference solution**

```python
def best_threshold(y_true, scores, cost_fp, cost_fn):
    best = None
    for threshold in sorted(set(scores) | {1.01}, reverse=True):
        cost = 0
        for label, score in zip(y_true, scores):
            flagged = score >= threshold
            if flagged and label == 0:
                cost += cost_fp
            elif not flagged and label == 1:
                cost += cost_fn
        if best is None or cost < best[1]:
            best = (threshold, cost)
    return best
```

**Explanation**

Including a threshold above 1 allows the option "flag nothing". Iterating from high to low with a strict comparison returns the highest threshold among ties, which means fewer alerts for the same cost. Choose the threshold on validation data and confirm it on test data.

## 3. Leakage-free pipeline

*Coding challenge*

**Reference solution**

```python
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def build_model(numeric, categorical):
    prepare = ColumnTransformer([
        ("numeric", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numeric),
        ("categorical", make_pipeline(
            SimpleImputer(strategy="most_frequent"), OneHotEncoder(handle_unknown="ignore")
        ), categorical),
    ])
    return Pipeline([("prepare", prepare), ("model", LogisticRegression(max_iter=1000))])


def evaluate(pipeline, X, y):
    folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=0)
    return round(float(cross_val_score(pipeline, X, y, cv=folds, scoring="roc_auc").mean()), 3)
```

**Explanation**

Because the pipeline is passed whole to cross-validation, imputation medians, scaling statistics and category lists are learned in each training fold. Testing with shuffled labels is a cheap leakage detector: if the score stays high, information is leaking.

## 4. Regularisation and scale

*Output prediction*

**Output**

```text
ridge zeros: 0
lasso zeros: 2
tree unchanged: True
lasso keeps shrunken feature: False
```

**Explanation**

Ridge shrinks but does not zero coefficients; lasso removes the two irrelevant features. Trees split on order, so multiplying a feature changes nothing. Dividing a useful feature by 1,000 would require a coefficient of 3,000, which the L1 penalty makes too expensive, so lasso discards the most important feature. Always standardise before penalised models.

## 5. The model that beats everyone

*Debugging exercise*

**Reference solution**

```python
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline


def evaluate():
    rng = np.random.default_rng(0)
    X = rng.normal(size=(100, 5000))
    y = rng.integers(0, 2, size=100)
    model = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
    return float(cross_val_score(model, X, y, cv=5).mean())


if __name__ == "__main__":
    print("accuracy near chance:", 0.35 <= evaluate() <= 0.65)
```

**Output of the corrected program**

```text
accuracy near chance: True
```

**Explanation**

Feature selection looked at all labels, including those of the validation folds. With 5,000 random features, 20 of them correlate with any labels by chance, and they correlate with the validation labels too. Moving selection into the pipeline repeats it inside each training fold, and the score returns to chance.

## 6. Learning curves and a prescription

*Implementation task*

**Model answer**

Use `sklearn.model_selection.learning_curve` with stratified folds and plot the mean with a one-standard-deviation band. Expect the shallow tree to have both curves close together at a mediocre score (bias): add depth or features; more rows will not help. Expect the unlimited tree to score 1.0 in training with a large gap (variance): limit depth, increase leaf size or use an ensemble. Expect the forest to keep a training score near 1.0 but a higher validation curve that is still rising if more data would help. A rising validation curve is the evidence needed to justify buying more labels.

**Explanation**

Learning curves turn "we need more data" from an opinion into a measurement.

## 7. Frame the problem

*Scenario*

**Model answer**

Unit: one appointment. Target: patient did not attend and did not cancel at least 24 hours before. Prediction moment: 48 hours before the appointment, when staff can still call. Features known then: previous no-show rate, days since booking, time and weekday, distance, appointment type, whether the reminder was opened. Exclude anything recorded later, such as same-day cancellations. Baseline: the rule "any no-show in the last two visits". Metric: the share of real no-shows among the 30 patients staff can call each day (precision at 30), because capacity is fixed. Action: a personal call offering to reschedule. The model alone changes nothing, so test calls chosen by the model against calls chosen at random or by rule. Risks: lower attendance may reflect poor transport or work constraints, so use the score to offer help, not to penalise patients, and compare error rates across groups.

**Explanation**

The frame ties the metric to staff capacity and measures the effect of the action, not only the accuracy of the score.

## 8. LLM, embeddings or boosted trees?

*Design decision*

**Model answer**

Use gradient-boosted trees for the final decision because most signal is structured, inference is cheap and decisions can be explained per claim with SHAP values. Convert the text into a small set of reviewed features: an LLM or fine-tuned classifier extracts structured facts such as "third party involved" or "inconsistent dates", each with a supporting quote, validated against a schema. These facts are easier to audit than raw embeddings. Start with a baseline that uses only structured fields, then measure the gain from text features to prove that they are worth their cost. Evaluate with cost-weighted metrics because a missed investigation costs more than an unnecessary one. If extraction fails, the model runs on structured fields alone and routes to normal handling. Keep a human decision for the investigate class. Log versions of the extractor, features and model with every decision.

**Explanation**

The LLM does what it is good at (reading text) and the tree model does what it is good at (deciding from tabular features). The boundary between them is a schema that can be tested and audited.
