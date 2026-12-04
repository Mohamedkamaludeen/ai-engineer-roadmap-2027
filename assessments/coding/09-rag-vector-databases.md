# Practical tasks — Module 09: Embeddings, Vector Databases and RAG

Solutions and explanations: `assessments/answer-keys/coding/09-rag-vector-databases.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Structure-aware chunker

*Coding challenge · Intermediate · Document ingestion*

Folder: `assessments/coding/exercises/09-rag-vector-databases/p01_structure_aware/`

**Problem**

Write `chunk_markdown(text, max_words, overlap=0)` returning a list of dictionaries with keys `id`, `path` and `text`. Split the document at headings (`#` to `######`). `path` is the list of current headings. Within a section, pack whole paragraphs (separated by blank lines) until `max_words` would be exceeded. A paragraph longer than `max_words` is split by words, with `overlap` words repeated between its pieces. `id` is `"<section number>-<chunk number>"`, both counted from 0 over sections that contain text.

**Input**

Markdown text, a positive integer `max_words` and `0 <= overlap < max_words`.

**Constraints**

- Heading lines are not part of `text`
- Ignore empty sections
- Lines starting with `#` inside fenced code blocks are not headings

**Starter code**

```python
def chunk_markdown(text, max_words, overlap=0):
    raise NotImplementedError
```

**Demo program**

```python
handbook = """# Refunds
Physical goods can be returned within 30 days of delivery.

## Digital goods
Downloads are refundable only if the file is defective.

Contact support with the order number and a screenshot.

# Shipping
Orders ship within two working days.
"""
for chunk in chunk_markdown(handbook, max_words=12):
    print(chunk["id"], " > ".join(chunk["path"]), "|", chunk["text"])
```

**Expected output of the demo**

```text
0-0 Refunds | Physical goods can be returned within 30 days of delivery.
1-0 Refunds > Digital goods | Downloads are refundable only if the file is defective.
1-1 Refunds > Digital goods | Contact support with the order number and a screenshot.
2-0 Shipping | Orders ship within two working days.
```

**Edge cases**

- Headings without text
- Code fences containing `#`
- A single paragraph longer than the limit

**Validation criteria**

- [ ] All tests pass
- [ ] You can show a chunk that would be ambiguous without its path

## 2. BM25, RRF and hybrid search

*Coding challenge · Intermediate · Retrieval*

Folder: `assessments/coding/exercises/09-rag-vector-databases/p02_bm25_rrf_and_hybrid/`

**Problem**

Write a class `BM25(documents, k1=1.5, b=0.75)` with `rank(query)` returning document indexes with a positive score, best first (ties by lower index). Tokenise with `[a-z0-9_]+` on lower-cased text. Use `idf = ln(1 + (N − df + 0.5) / (df + 0.5))`. Write `rrf(rankings, k=60)` that fuses lists of ids and returns ids from best to worst (ties by first appearance).

**Input**

A list of strings, a query, and a list of rankings.

**Constraints**

- Standard library only
- A repeated query term counts once

**Starter code**

```python
class BM25:
    def __init__(self, documents, k1=1.5, b=0.75):
        raise NotImplementedError

    def rank(self, query):
        raise NotImplementedError


def rrf(rankings, k=60):
    raise NotImplementedError
```

**Demo program**

```python
docs = ["Reset the router to factory settings", "Error NET_77 means the cable is unplugged",
        "Restarting your modem fixes most connection problems", "Router NET_77 firmware notes"]
keyword = BM25(docs).rank("router NET_77")
vector = [2, 0, 1]
print("keyword:", keyword)
print("vector: ", vector)
print("hybrid: ", rrf([keyword, vector]))
```

**Expected output of the demo**

```text
keyword: [3, 0, 1]
vector:  [2, 0, 1]
hybrid:  [0, 1, 3, 2]
```

**Edge cases**

- Query without matches
- Repeated terms in the query
- One ranking empty

**Validation criteria**

- [ ] All tests pass
- [ ] You can calculate the RRF result of the demo on paper

## 3. Retrieval evaluation harness

*Coding challenge · Advanced · Evaluation and operations*

Folder: `assessments/coding/exercises/09-rag-vector-databases/p03_retrieval_evaluation/`

**Problem**

Write `evaluate(cases, search, k)` where each case is `{"query", "relevant": set, "type"}` and `search(query)` returns a ranked list of ids. Return a dictionary with `overall` and one entry per type, each containing `n`, `recall`, `precision`, `mrr` and `ndcg` at k, averaged over cases and rounded to 3 decimals. Use binary relevance for nDCG. Cases with an empty `relevant` set are unanswerable: leave them out of these metrics and report `unanswerable` (count) at the top level.

**Input**

A list of cases, a search function and an integer k.

**Constraints**

- Precision@k divides by k
- A duplicate id in the results counts only at its first position
- The ideal DCG uses `min(k, number of relevant)`

**Starter code**

```python
import math


def evaluate(cases, search, k):
    raise NotImplementedError
```

**Demo program**

```python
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
```

**Expected output of the demo**

```text
k = 1 {'n': 3, 'recall': 0.333, 'precision': 0.333, 'mrr': 0.333, 'ndcg': 0.333}
k = 3 {'n': 3, 'recall': 1.0, 'precision': 0.444, 'mrr': 0.611, 'ndcg': 0.731}
identifier: 1.0 paraphrase: 0.417
```

**Edge cases**

- Unanswerable queries
- Duplicate ids in results
- Fewer results than k

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain each metric with the demo data

## 4. Approximate search and filters

*Output prediction · Intermediate · Vector indexes and databases*

Needs: numpy

Folder: `assessments/coding/exercises/09-rag-vector-databases/p04_approximate_search/`

**Problem**

This toy IVF index assigns vectors to the nearest of four centroids and searches only `nprobe` lists. Predict how recall changes with nprobe and what post-filtering returns.

**Program**

```python
import numpy as np

rng = np.random.default_rng(0)
vectors = rng.normal(size=(4000, 16))
vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
tenant = np.arange(4000) % 200
centroids = vectors[:4]
lists = (vectors @ centroids.T).argmax(axis=1)
queries = vectors[100:150] + 0.3 * rng.normal(size=(50, 16))


def exact(q, k=10):
    return set(np.argsort(-(vectors @ q))[:k])


def ivf(q, nprobe, k=10):
    probe = np.argsort(-(centroids @ q))[:nprobe]
    ids = np.flatnonzero(np.isin(lists, probe))
    return set(ids[np.argsort(-(vectors[ids] @ q))[:k]])


previous = 0
for nprobe in (1, 2, 4):
    recall = np.mean([len(exact(q) & ivf(q, nprobe)) / 10 for q in queries])
    print(nprobe, "recall higher than before:", bool(recall > previous), "| perfect:", bool(recall == 1.0))
    previous = recall

post = [sum(tenant[i] == 7 for i in exact(q)) for q in queries]
print("queries with no result after post-filtering:", sum(n == 0 for n in post), "of 50")
pre = [len([i for i in np.flatnonzero(tenant == 7)][:10]) for q in queries]
print("results with pre-filtering:", set(pre))
```

**Validation criteria**

- [ ] Trend of recall predicted
- [ ] You can explain why a larger k is only a partial fix for post-filtering

## 5. Citations that prove nothing

*Debugging exercise · Advanced · Generation with evidence*

Folder: `assessments/coding/exercises/09-rag-vector-databases/p05_citations_that_prove/`

**Problem**

This verifier should reject answers with unsupported citations. It accepts almost everything. Find the defects.

**Program**

```python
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
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain what this check still cannot detect

## 6. Incremental ingestion with deletions

*Implementation task · Intermediate · Document ingestion*

**Problem**

Build an ingestion command for a folder of Markdown files that stores chunks, embeddings (any model or a deterministic fake) and metadata. It must process only changed files, remove chunks of deleted files, and record the embedding model and version.

**Expected result**

First run: all files processed. Second run without changes: zero embeddings created. After editing one file: only its chunks are replaced. After deleting one: its chunks disappear. After changing the model name: a full rebuild into a new index version.

**Validation criteria**

- [ ] Second run creates no embeddings
- [ ] Deletions handled, with protection against mass deletion
- [ ] Readers never see a half-updated document
- [ ] Model version stored with the index

## 7. Why are the answers wrong?

*Scenario · Advanced · Evaluation and operations*

**Problem**

You receive 40 failed cases from a benefits assistant: 9 questions concern benefits that are not documented; in 11 cases the answer is in a PDF table that was extracted as a list of unrelated numbers; in 6 cases the right passage is ranked 8 to 20 while the top 5 are used; in 4 cases the passage is in context but the model answered from an older version of the same policy; in 7 cases the user's follow-up question was searched literally ("and for part-time?"); 3 expected answers were themselves wrong. Make the plan.

**Expected result**

A ranking of measures by number of cases and effort, with a metric to verify each one.

**Validation criteria**

- [ ] Labels corrected first
- [ ] Content gaps handled as a process with abstention
- [ ] A metric for each measure
- [ ] Re-analysis after changes

## 8. Vector store for a multi-tenant SaaS

*Design decision · Advanced · Vector indexes and databases*

**Problem**

A SaaS product with 3,000 tenants adds document search. Most tenants have under 10,000 chunks, while five have over 4 million. Documents are edited often, permissions are per folder, the platform runs on PostgreSQL, and the team has four people. Choose storage, isolation and indexing, and describe how the design grows.

**Expected result**

A decision with isolation, index strategy for small and large tenants, permission handling, operations and migration path.

**Validation criteria**

- [ ] Different strategy for small and large tenants
- [ ] Isolation enforced in the database
- [ ] Permission filter before generation
- [ ] A clear trigger for migration
