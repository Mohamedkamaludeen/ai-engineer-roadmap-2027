"""Score your FAQ matcher.

Usage:  python validation/check.py matches.jsonl
One line per query: {"id": "U00", "ranking": ["F03", "F04", "F13"], "answered": true}
Set "answered" to false if no FAQ fits. Then the application should offer a contact option.
"""
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
LIMITS = {"hit@1": 0.65, "hit@3": 0.85, "correctly not answered": 0.5, "wrongly refused": 0.2}


def load(path):
    return {r["id"]: r for r in (json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines() if x.strip())}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    truth, yours = load(BASE / "labels.jsonl"), load(sys.argv[1])
    if set(truth) - set(yours):
        raise SystemExit(f"FAIL: missing ids {sorted(set(truth) - set(yours))[:5]}")
    known = [i for i, t in truth.items() if t["faq"]]
    unknown = [i for i, t in truth.items() if not t["faq"]]
    share = lambda items: sum(items) / len(items)
    results = {
        "hit@1": share([yours[i]["ranking"][:1] == [truth[i]["faq"]] for i in known]),
        "hit@3": share([truth[i]["faq"] in yours[i]["ranking"][:3] for i in known]),
        "correctly not answered": share([not yours[i]["answered"] for i in unknown]),
        "wrongly refused": share([not yours[i]["answered"] for i in known]),
    }
    good = {n: v <= LIMITS[n] if n == "wrongly refused" else v >= LIMITS[n] for n, v in results.items()}
    for name, value in results.items():
        print(f"{'ok  ' if good[name] else 'LOW '}{name:24}{value:6.1%}  ({'at most' if name == 'wrongly refused' else 'at least'} {LIMITS[name]:.0%})")
    baseline = json.loads((BASE.parent / "expected" / "reference_results.json").read_text(encoding="utf-8"))
    print("\nTF-IDF baseline:", baseline["tfidf_baseline"])
    print("PASSED" if all(good.values()) else "NOT YET")
    raise SystemExit(not all(good.values()))
