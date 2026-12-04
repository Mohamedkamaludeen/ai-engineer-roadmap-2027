import pytest
from exercise import confusion, report


def test_confusion_counts():
    assert confusion([1, 1, 0, 0, 1], [1, 0, 1, 0, 1]) == (2, 1, 1, 1)


def test_worked_example():
    y_true = [1] * 60 + [0] * 940
    y_pred = [1] * 40 + [0] * 20 + [1] * 10 + [0] * 930
    assert report(y_true, y_pred) == {"accuracy": 0.97, "precision": 0.8, "recall": 0.6667, "f1": 0.7273}


def test_always_negative_model():
    r = report([0] * 99 + [1], [0] * 100)
    assert r["accuracy"] == 0.99 and r["recall"] == 0.0 and r["precision"] == 0.0 and r["f1"] == 0.0


def test_bad_input():
    for args in (([], []), ([1], [1, 0])):
        with pytest.raises(ValueError):
            report(*args)
