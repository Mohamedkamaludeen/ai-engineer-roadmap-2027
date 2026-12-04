"""Score your predictions for the test and field images. Needs numpy.

Usage:  python validation/check.py predictions_test.csv predictions_field.csv
Each file has the columns index,label with label in: circle, square, triangle, cross, ring.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "data"))
from make_data import CLASSES, SPLITS, make  # noqa: E402

LIMITS = {"test": 0.94, "field": 0.72}


def score(split, path):
    _, labels = make(**SPLITS[split])
    with open(path, encoding="utf-8", newline="") as handle:
        yours = {int(r["index"]): r["label"] for r in csv.DictReader(handle)}
    if set(yours) != set(range(len(labels))):
        raise SystemExit(f"FAIL: {path} must contain each index from 0 to {len(labels) - 1} once")
    truth = [CLASSES[k] for k in labels]
    correct = sum(yours[i] == t for i, t in enumerate(truth))
    confusions = Counter((t, yours[i]) for i, t in enumerate(truth) if yours[i] != t)
    print(f"{split:6} accuracy {correct / len(truth):.3f} (limit {LIMITS[split]})")
    for (actual, predicted), count in confusions.most_common(3):
        print(f"         {count:>3} x {actual} recognised as {predicted}")
    return correct / len(truth) >= LIMITS[split]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    results = [score("test", sys.argv[1]), score("field", sys.argv[2])]
    print("PASSED" if all(results) else "NOT YET")
    raise SystemExit(not all(results))
