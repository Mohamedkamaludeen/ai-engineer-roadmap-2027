"""Score your churn ranking as a business decision.

Usage:  python validation/check.py scores.csv
scores.csv needs the columns customer_id,churn_score (higher = more likely to leave).
The team can call 300 of the 3,000 customers. A call costs 8. It keeps 30% of real churners, each worth 240.
"""
import csv
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
CALLS, COST, SAVE_RATE, VALUE = 300, 8, 0.3, 240


def auc(labels, scores):
    order = sorted(range(len(scores)), key=lambda i: scores[i])
    ranks, i = [0.0] * len(scores), 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and scores[order[j + 1]] == scores[order[i]]:
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    positives = sum(labels)
    rank_sum = sum(r for r, y in zip(ranks, labels) if y)
    return (rank_sum - positives * (positives + 1) / 2) / (positives * (len(labels) - positives))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    with open(BASE / "test_labels.csv", encoding="utf-8", newline="") as handle:
        truth = {r["customer_id"]: int(r["churned_next_month"]) for r in csv.DictReader(handle)}
    with open(sys.argv[1], encoding="utf-8", newline="") as handle:
        yours = {r["customer_id"]: float(r["churn_score"]) for r in csv.DictReader(handle)}
    if set(truth) != set(yours):
        raise SystemExit("FAIL: the customer ids do not match data/customers_test.csv")
    ids = sorted(truth)
    area = auc([truth[i] for i in ids], [yours[i] for i in ids])
    called = sorted(ids, key=lambda i: -yours[i])[:CALLS]
    hits = sum(truth[i] for i in called)
    value = hits * SAVE_RATE * VALUE - CALLS * COST
    reference = json.loads((BASE.parent / "expected" / "reference_results.json").read_text(encoding="utf-8"))
    print(f"AUC {area:.3f} | churners among {CALLS} calls: {hits} | campaign value: {value:.0f}\n")
    for name, row in reference["measured"].items():
        print(f"  AUC {row['auc']:.3f}  value {row['campaign_value']:>6.0f}  {name}")
    limits = reference["pass_if"]
    passed = area >= limits["auc_at_least"] and value >= limits["campaign_value_at_least"]
    if area < 0.62:
        print("\nA low test score after a brilliant validation score is the typical sign of leakage. Which columns are only filled after a customer decides to leave?")
    print(f"\n{'PASSED' if passed else 'NOT YET'}: AUC at least {limits['auc_at_least']} and value at least {limits['campaign_value_at_least']}")
    raise SystemExit(not passed)
