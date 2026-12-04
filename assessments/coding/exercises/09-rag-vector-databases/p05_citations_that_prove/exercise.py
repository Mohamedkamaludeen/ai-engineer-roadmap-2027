"""Citations that prove nothing (task 09.p05)

The problem is described in assessments/coding/09-rag-vector-databases.md
"""
import re


def verify(answer, sources):
    """answer: list of {"claim", "source_id", "quote"}; sources: {id: text}"""
    ok = False
    for item in answer:
        text = sources.get(item["source_id"], item["quote"])
        if item["quote"][:5].lower() in text.lower():
            ok = True
    return ok


if __name__ == "__main__":
    sources = {"s1": "Refunds are possible within 30 days."}
    answer = [
        {"claim": "Refunds within 30 days", "source_id": "s1", "quote": "within 30 days"},
        {"claim": "Refunds are free", "source_id": "s9", "quote": "Refunds cost nothing"},
    ]
    print(verify(answer, sources))
