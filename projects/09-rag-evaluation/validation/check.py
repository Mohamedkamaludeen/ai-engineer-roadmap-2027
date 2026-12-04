"""Compare the metrics of your evaluation system with the expected values.

Usage:  python validation/check.py my_metrics.json
Use the metric names and definitions from the project README. Values may differ by 0.005.
"""
import json
import sys
from pathlib import Path

EXPECTED = Path(__file__).resolve().parent.parent / "expected" / "metrics.json"


def flat(data, prefix=""):
    for key, value in data.items():
        if isinstance(value, dict):
            yield from flat(value, f"{prefix}{key}.")
        else:
            yield prefix + key, value


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    expected = dict(flat(json.loads(EXPECTED.read_text(encoding="utf-8"))))
    yours = dict(flat(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))))
    bad = 0
    for name, value in expected.items():
        ok = isinstance(yours.get(name), (int, float)) and abs(yours[name] - value) <= 0.005
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name:38} expected {value:<7} yours {yours.get(name, 'missing')}")
    print("\nPASSED" if not bad else f"\n{bad} metric(s) differ")
    raise SystemExit(bool(bad))
