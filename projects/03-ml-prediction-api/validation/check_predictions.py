"""Score your predictions for the unseen listings.

Usage:  python validation/check_predictions.py predictions.csv
predictions.csv needs the columns id,monthly_rent and one row for each id in data/test_features.csv.
"""
import csv
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent


def read(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return {row["id"]: float(row["monthly_rent"]) for row in csv.DictReader(handle)}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    truth, yours = read(BASE / "test_labels.csv"), read(sys.argv[1])
    if set(truth) != set(yours):
        raise SystemExit(f"FAIL: {len(set(truth) - set(yours))} ids missing, {len(set(yours) - set(truth))} unknown ids")
    reference = json.loads((BASE.parent / "expected" / "reference_results.json").read_text(encoding="utf-8"))
    errors = [abs(truth[i] - yours[i]) for i in truth]
    mae = sum(errors) / len(errors)
    print(f"your MAE: {mae:.1f}")
    for name, value in reference["measured"].items():
        print(f"  {value:>7.1f}  {name}")
    limit = reference["pass_if_mae_at_most"]
    passed = mae <= limit
    if mae < reference["measured"]["histogram gradient boosting"] * 0.6:
        print("Suspiciously good. The test labels are in this folder: make sure they did not reach your training data.")
    print(f"{'PASSED' if passed else 'NOT YET'}: the limit is {limit:.0f}")
    raise SystemExit(not passed)
