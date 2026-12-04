"""Reference solution for Project 09 - RAG Evaluation System (metric definitions only).

Produces projects/09-rag-evaluation/expected/metrics.json from the recorded answers.
A complete project also needs a runner, a report, a gate and tests; see the project README.

Usage:  python 09_rag_metrics.py projects/09-rag-evaluation/data metrics.json
"""
from __future__ import annotations

import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path


def load(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else 0.0


def retrieval(row, k):
    """Recall@k, reciprocal rank and nDCG@k for one answerable question."""
    wanted, top = set(row["relevant_docs"]), row["retrieved"][:k]
    hits = [doc in wanted for doc in top]
    ideal = sum(1 / math.log2(i + 2) for i in range(min(k, len(wanted))))
    return {
        "recall": sum(hits) / len(wanted),
        "mrr": next((1 / (i + 1) for i, hit in enumerate(hits) if hit), 0.0),
        "ndcg": sum(1 / math.log2(i + 2) for i, hit in enumerate(hits) if hit) / ideal,
    }


def metrics(folder):
    folder = Path(folder)
    rows = load(folder / "recorded_answers.jsonl")
    human = {h["id"]: h for h in load(folder / "human_labels.jsonl")}
    judge = {j["id"]: j["judge_correct"] for j in load(folder / "judge_labels.jsonl")}
    answerable = [r for r in rows if r["answerable"]]
    answered = [r for r in rows if not r["abstained"]]
    result = {"questions": len(rows), "answerable": len(answerable)}
    for k in (1, 3, 5):
        scores = [retrieval(r, k) for r in answerable]
        result |= {f"{name}@{k}": mean(s[name] for s in scores) for name in ("recall", "mrr", "ndcg")}
    result["faithfulness"] = mean(mean(c["supported"] for c in r["claims"]) for r in answered)
    result["citation_precision"] = mean(c["supports_claim"] for r in answered for c in r["citations"])
    result["correctness"] = mean(human[r["id"]]["human_correct"] for r in rows)
    result["false_abstention_rate"] = mean(r["abstained"] for r in answerable)
    result["missed_abstention_rate"] = mean(not r["abstained"] for r in rows if not r["answerable"])
    by_type = defaultdict(list)
    for r in rows:
        by_type[r["type"]].append(human[r["id"]]["human_correct"])
    result["correctness_by_type"] = {t: mean(v) for t, v in sorted(by_type.items())}
    result["failures_by_stage"] = dict(sorted(Counter(h["failure_stage"] for h in human.values() if h["failure_stage"]).items()))
    good = [judge[i] for i, h in human.items() if h["human_correct"]]
    bad = [not judge[i] for i, h in human.items() if not h["human_correct"]]
    agreement = mean(judge[i] == h["human_correct"] for i, h in human.items())
    result["judge"] = {"agreement": agreement, "accepts_good_answers": mean(good), "detects_bad_answers": mean(bad), "pass_rate_reported": mean(judge.values())}
    tidy = lambda v: {k: tidy(x) for k, x in v.items()} if isinstance(v, dict) else round(v, 3) if isinstance(v, float) else v
    return tidy(result)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    report = metrics(sys.argv[1])
    Path(sys.argv[2]).parent.mkdir(parents=True, exist_ok=True)
    Path(sys.argv[2]).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))
