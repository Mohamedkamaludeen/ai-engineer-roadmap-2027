"""Score your labels for the test texts.

Usage:  python validation/check.py predictions.csv        (columns: id,label)
"""
import csv
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return {r["id"]: r["label"] for r in csv.DictReader(handle)}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    truth, yours = read(BASE / "test_labels.csv"), read(sys.argv[1])
    if set(truth) != set(yours):
        raise SystemExit("FAIL: the ids do not match data/test_texts.csv")
    f1s = []
    print(f"{'label':18}{'precision':>10}{'recall':>8}{'f1':>7}")
    for label in sorted(set(truth.values())):
        tp = sum(truth[i] == label == yours[i] for i in truth)
        predicted, actual = sum(v == label for v in yours.values()), sum(v == label for v in truth.values())
        p, r = tp / predicted if predicted else 0.0, tp / actual
        f1s.append(2 * p * r / (p + r) if p + r else 0.0)
        print(f"{label:18}{p:>10.3f}{r:>8.3f}{f1s[-1]:>7.3f}")
    macro = sum(f1s) / len(f1s)
    reference = json.loads((BASE.parent / "expected" / "reference_results.json").read_text(encoding="utf-8"))
    limit = reference["pass_if_macro_f1_at_least"]
    print(f"\nmacro F1 {macro:.3f}")
    for name, value in reference["measured"].items():
        print(f"  {value:.3f}  {name}")
    print("PASSED" if macro >= limit else "NOT YET", f"(limit {limit})")
    raise SystemExit(macro < limit)
