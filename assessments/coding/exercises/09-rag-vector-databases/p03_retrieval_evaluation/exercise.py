"""Retrieval evaluation harness (task 09.p03)

The problem is described in assessments/coding/09-rag-vector-databases.md
"""
import math


def evaluate(cases, search, k):
    raise NotImplementedError


if __name__ == "__main__":
    index = {"error 4412": ["d1", "d9", "d3"], "cannot log in": ["d8", "d2", "d5"], "leave policy": ["d7", "d4", "d6"]}
    cases = [
        {"query": "error 4412", "relevant": {"d1"}, "type": "identifier"},
        {"query": "cannot log in", "relevant": {"d2", "d5"}, "type": "paraphrase"},
        {"query": "leave policy", "relevant": {"d6"}, "type": "paraphrase"},
        {"query": "CEO's birthday", "relevant": set(), "type": "unanswerable"},
    ]
    for k in (1, 3):
        report = evaluate(cases, index.get, k)
        print("k =", k, report["overall"])
    print("identifier:", report["identifier"]["mrr"], "paraphrase:", report["paraphrase"]["mrr"])
