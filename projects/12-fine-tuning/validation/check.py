"""Score the generated JSON of one system on the 120 test messages.

Usage:  python validation/check.py outputs.jsonl [more_outputs.jsonl ...]
Each line: {"id": "X0500", "output": "<raw text from the model>", "latency_ms": 120}   (latency_ms is optional)
"""
import json
import sys
from pathlib import Path

EXPECTED = Path(__file__).resolve().parent / "test_expected.jsonl"
FIELDS = ["product", "issue", "urgency", "refund_requested", "order_number"]


def wilson(correct, n, z=1.96):
    p = correct / n
    centre, half = p + z * z / (2 * n), z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5
    return (centre - half) / (1 + z * z / n), (centre + half) / (1 + z * z / n)


def parse(text):
    try:
        value = json.loads(text)
    except (TypeError, json.JSONDecodeError):
        return None
    return value if isinstance(value, dict) and set(value) == set(FIELDS) else None


def evaluate(path, truth):
    outputs = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            outputs[row["id"]] = row
    valid = exact = 0
    fields = dict.fromkeys(FIELDS, 0)
    for key, expected in truth.items():
        answer = parse(outputs.get(key, {}).get("output"))
        valid += answer is not None
        exact += answer == expected
        for name in FIELDS:
            fields[name] += answer is not None and answer[name] == expected[name]
    n = len(truth)
    low, high = wilson(exact, n)
    print(f"\n{path}\n  valid JSON with the right keys: {valid / n:.1%}\n  all fields correct:             {exact / n:.1%} (95% interval {low:.1%} to {high:.1%})")
    print("  per field: " + ", ".join(f"{k} {v / n:.1%}" for k, v in fields.items()))
    latencies = sorted(r["latency_ms"] for r in outputs.values() if "latency_ms" in r)
    if latencies:
        print(f"  latency p50 {latencies[len(latencies) // 2]} ms, p95 {latencies[int(len(latencies) * 0.95)]} ms")
    return valid / n, exact / n


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    truth = {r["id"]: r["expected"] for r in map(json.loads, EXPECTED.read_text(encoding="utf-8").splitlines())}
    results = [evaluate(path, truth) for path in sys.argv[1:]]
    passed = any(v >= 0.98 and e >= 0.9 for v, e in results)
    print("\nPASSED: at least one system reaches 98% valid and 90% completely correct" if passed else "\nNOT YET: aim for 98% valid JSON and 90% completely correct answers")
    raise SystemExit(not passed)
