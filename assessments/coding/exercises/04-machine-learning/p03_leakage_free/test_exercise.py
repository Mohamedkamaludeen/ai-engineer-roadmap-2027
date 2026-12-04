import numpy as np
import pandas as pd
from exercise import build_model, evaluate
from sklearn.pipeline import Pipeline


def data(n=400):
    rng = np.random.default_rng(0)
    X = pd.DataFrame({
        "age": rng.normal(40, 10, n),
        "spend": rng.gamma(2, 50, n),
        "plan": rng.choice(["free", "pro"], n),
    })
    logit = 0.08 * (X["age"] - 40) + 1.5 * (X["plan"] == "pro") - 0.7
    y = pd.Series((rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int))
    X.loc[::17, "spend"] = np.nan
    return X, y


def test_structure():
    model = build_model(["age", "spend"], ["plan"])
    assert isinstance(model, Pipeline) and "model" in model.named_steps


def test_handles_missing_and_unknown():
    X, y = data()
    model = build_model(["age", "spend"], ["plan"]).fit(X, y)
    row = pd.DataFrame({"age": [np.nan], "spend": [10.0], "plan": ["enterprise"]})
    assert 0.0 <= model.predict_proba(row)[0, 1] <= 1.0


def test_score_is_reasonable():
    X, y = data()
    assert evaluate(build_model(["age", "spend"], ["plan"]), X, y) > 0.7


def test_random_labels_score_near_half():
    X, y = data()
    shuffled = y.sample(frac=1, random_state=1).reset_index(drop=True)
    assert 0.38 < evaluate(build_model(["age", "spend"], ["plan"]), X, shuffled) < 0.62
