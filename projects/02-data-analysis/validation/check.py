"""Compare your findings.json with the expected findings.

Usage:  python validation/check.py path/to/findings.json
Counts must match exactly. Other numbers may differ by 2% (or 0.2) to allow for small choices.
"""
import json
import sys
from pathlib import Path

EXPECTED = Path(__file__).resolve().parent.parent / "expected" / "findings.json"


def compare(expected, actual, path=""):
    problems = []
    for key, value in expected.items():
        name = f"{path}{key}"
        if key not in actual:
            problems.append(f"{name}: missing")
        elif isinstance(value, dict):
            problems += compare(value, actual[key], name + ".")
        elif isinstance(value, float):
            if not isinstance(actual[key], (int, float)) or abs(actual[key] - value) > max(0.2, abs(value) * 0.02):
                problems.append(f"{name}: expected about {value}, yours {actual[key]}")
        elif actual[key] != value:
            problems.append(f"{name}: expected {value}, yours {actual[key]}")
    return problems


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    found = compare(json.loads(EXPECTED.read_text(encoding="utf-8")), json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    print("\n".join(found) if found else "PASSED: all findings match")
    raise SystemExit(bool(found))
