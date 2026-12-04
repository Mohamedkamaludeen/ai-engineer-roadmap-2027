# Solutions — Module 09: Embeddings, Vector Databases and RAG

## 1. Structure-aware chunker

*Coding challenge*

**Reference solution**

````python
import re


def _sections(text):
    path, body, fenced = [], [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        heading = None if fenced else re.match(r"^(#{1,6})\s+(.*\S)\s*$", line)
        if heading:
            yield [title for _, title in path], "\n".join(body)
            level = len(heading.group(1))
            path = [p for p in path if p[0] < level] + [(level, heading.group(2))]
            body = []
        else:
            body.append(line)
    yield [title for _, title in path], "\n".join(body)


def _pieces(body, max_words, overlap):
    current, used = [], 0
    for paragraph in re.split(r"\n\s*\n", body.strip()):
        words = paragraph.split()
        if len(words) > max_words:
            if current:
                yield "\n\n".join(current)
                current, used = [], 0
            step = max_words - overlap
            for start in range(0, len(words), step):
                yield " ".join(words[start:start + max_words])
                if start + max_words >= len(words):
                    break
            continue
        if current and used + len(words) > max_words:
            yield "\n\n".join(current)
            current, used = [], 0
        current.append(paragraph.strip())
        used += len(words)
    if current:
        yield "\n\n".join(current)


def chunk_markdown(text, max_words, overlap=0):
    chunks, number = [], 0
    for path, body in _sections(text):
        if not body.strip():
            continue
        for n, piece in enumerate(_pieces(body, max_words, overlap)):
            chunks.append({"id": f"{number}-{n}", "path": path, "text": piece})
        number += 1
    return chunks
````

**Explanation**

A stack of headings gives every chunk its context path, which you prepend before embedding. Packing whole paragraphs keeps sentences intact; only oversized paragraphs are split, with overlap. The "no text is lost" test is the most important one for any chunker.

## 2. BM25, RRF and hybrid search

*Coding challenge*

**Reference solution**

```python
import math
import re
from collections import Counter


def tokens(text):
    return re.findall(r"[a-z0-9_]+", text.lower())


class BM25:
    def __init__(self, documents, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.counts = [Counter(tokens(d)) for d in documents]
        self.lengths = [sum(c.values()) for c in self.counts]
        self.average = sum(self.lengths) / len(documents) if documents else 0.0
        df = Counter(term for c in self.counts for term in c)
        n = len(documents)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def score(self, terms, index):
        counts = self.counts[index]
        norm = self.k1 * (1 - self.b + self.b * self.lengths[index] / self.average)
        return sum(
            self.idf[t] * counts[t] * (self.k1 + 1) / (counts[t] + norm)
            for t in terms if counts[t]
        )

    def rank(self, query):
        terms = set(tokens(query))
        scored = [(self.score(terms, i), i) for i in range(len(self.counts))]
        return [i for s, i in sorted(scored, key=lambda p: (-p[0], p[1])) if s > 0]


def rrf(rankings, k=60):
    scores = {}
    for ranking in rankings:
        for position, item in enumerate(ranking, start=1):
            scores[item] = scores.get(item, 0.0) + 1 / (k + position)
    return sorted(scores, key=lambda item: -scores[item])
```

**Explanation**

BM25 improves on TF-IDF with saturation (the tenth occurrence adds little) and length normalisation. RRF ignores score scales and rewards documents that appear high in several lists. In the demo, the "vector" list is fixed so you can follow the fusion by hand.

## 3. Retrieval evaluation harness

*Coding challenge*

**Reference solution**

```python
import math


def _metrics(relevant, results, k):
    top = list(dict.fromkeys(results))[:k]
    hits = [item in relevant for item in top]
    dcg = sum(1 / math.log2(i + 2) for i, hit in enumerate(hits) if hit)
    ideal = sum(1 / math.log2(i + 2) for i in range(min(k, len(relevant))))
    return {
        "recall": sum(hits) / len(relevant),
        "precision": sum(hits) / k,
        "mrr": next((1 / (i + 1) for i, hit in enumerate(hits) if hit), 0.0),
        "ndcg": dcg / ideal,
    }


def evaluate(cases, search, k):
    groups, unanswerable = {"overall": []}, 0
    for case in cases:
        if not case["relevant"]:
            unanswerable += 1
            continue
        row = _metrics(case["relevant"], search(case["query"]), k)
        groups["overall"].append(row)
        groups.setdefault(case["type"], []).append(row)
    report = {"unanswerable": unanswerable}
    for name, rows in groups.items():
        report[name] = {"n": len(rows)} | {
            metric: round(sum(r[metric] for r in rows) / len(rows), 3) if rows else 0.0
            for metric in ("recall", "precision", "mrr", "ndcg")
        }
    return report
```

**Explanation**

Segmenting by query type is what makes the harness useful: an average of 0.6 can hide perfect identifiers and useless paraphrases. Unanswerable questions need a different metric (correct abstention), so they are counted and kept out of the averages.

## 4. Approximate search and filters

*Output prediction*

**Output**

```text
1 recall higher than before: True | perfect: False
2 recall higher than before: True | perfect: False
4 recall higher than before: True | perfect: True
queries with no result after post-filtering: 48 of 50
results with pre-filtering: {10}
```

**Explanation**

Probing more lists finds more true neighbours; probing all lists is exact search. A tenant with 0.5% of the data rarely appears in the global top 10, so post-filtering returns nothing for most queries. Pre-filtering searches within the tenant and always finds ten results.

## 5. Citations that prove nothing

*Debugging exercise*

**Reference solution**

```python
import re
import unicodedata

MIN_WORDS = 3


def _normal(text):
    text = unicodedata.normalize("NFKC", text).lower()
    return re.sub(r"[^\w%]+", " ", text).strip()


def verify(answer, sources):
    """Return (accepted, problems)."""
    problems = []
    for item in answer:
        source = sources.get(item["source_id"])
        quote = _normal(item["quote"])
        if source is None:
            problems.append((item["claim"], "unknown source"))
        elif len(quote.split()) < MIN_WORDS:
            problems.append((item["claim"], "quote too short"))
        elif f" {quote} " not in f" {_normal(source)} ":
            problems.append((item["claim"], "quote not in source"))
    return bool(answer) and not problems, problems


if __name__ == "__main__":
    sources = {"s1": "Refunds are possible within 30 days."}
    answer = [
        {"claim": "Refunds within 30 days", "source_id": "s1", "quote": "within 30  days"},
        {"claim": "Refunds are free", "source_id": "s9", "quote": "Refunds cost nothing"},
    ]
    print(verify(answer, sources))
```

**Output of the corrected program**

```text
(False, [('Refunds are free', 'unknown source')])
```

**Explanation**

1. One valid citation makes `ok` true for the whole answer. 2. An unknown source falls back to the quote itself, so an invented source always "matches". 3. Only the first five characters are compared. The fix reports each problem, requires a minimum length and matches whole words, so "30 days" does not match "300 days". This proves that the quote exists, not that it supports the claim; add sampled entailment checks for that.

## 6. Incremental ingestion with deletions

*Implementation task*

**Model answer**

Keep a manifest table with document id (the relative path), content hash, chunk ids, embedding model and index version. On each run compare the folder with the manifest to get the sets new, changed, deleted and unchanged. Process changed documents in one transaction: insert new chunks, then delete the old ones, so readers see either version and never a mixture or a gap. Use batches with retries for embedding and cache embeddings by the hash of chunk text plus model, which avoids paying again for unchanged chunks in a changed file. A model change creates a new index version that is built beside the old one, and a pointer is switched after a quality check. Print counts for every category and fail if more than a set share of documents would be deleted, because an empty source folder is usually an error.

**Explanation**

The manifest turns ingestion into a reconciliation loop, the same idea as a Kubernetes controller: compare desired state with actual state and apply the difference.

## 7. Why are the answers wrong?

*Scenario*

**Model answer**

1. Tables (11 cases, 28%): use layout-aware extraction, store each table as Markdown with its title and also as one sentence per row; verify with a table question set. 2. Follow-ups (7): rewrite questions into standalone queries with a small model; low effort; verify with recall@5 on multi-turn cases. 3. Ranking (6): retrieve 30 and rerank to 5; verify recall@5 against recall@30. 4. Versions (4): remove superseded documents from the index or filter by validity date; verify that no expired document can be retrieved. 5. Missing content (9): not a technical fix; give the content owner a list of unanswered questions, and make sure that the assistant abstains today. 6. Labels (3): correct the evaluation set first, because it distorts all measurements. Order by effort and effect: labels, follow-ups, versions, ranking, tables, with the content list sent immediately. Repeat the failure analysis after each step, because the distribution will change.

**Explanation**

None of the measures is "use a better model". The classification by stage gives the plan almost automatically.

## 8. Vector store for a multi-tenant SaaS

*Design decision*

**Model answer**

Start with PostgreSQL and pgvector, because permissions and edits are transactional and the team already operates it. Table `chunks` with tenant_id, document_id, folder_id, version, text, a tsvector for keyword search and the embedding, partitioned by tenant hash, with row-level security on tenant_id as a second line of defence. Small tenants: exact search over the tenant's rows is fast (10,000 vectors take a few milliseconds) and has perfect recall, so they need no approximate index. Large tenants: own partitions with an HNSW index and half-precision vectors to save memory. Folder permissions are resolved at query time into a list of allowed folders and applied as a filter, using iterative scans or over-fetching for selective filters. Keyword and vector results are fused with RRF. Hide everything behind a `search(tenant, user, query)` interface with a recorded evaluation set, so that the five large tenants can move to a dedicated engine if p95 or index maintenance becomes a problem. Monitor p95 per tenant size, recall against exact search, index size and dead rows after edits.

**Explanation**

The skewed tenant distribution is the key fact: one strategy for all would be wasteful for 2,995 tenants or inadequate for five.
