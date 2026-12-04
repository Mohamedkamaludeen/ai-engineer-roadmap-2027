# Validation answers — Module 09: Embeddings, Vector Databases and RAG

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Embeddings for retrieval

### Embedding models

1. *Explain:* What is asymmetric search, and why do some models need a query prefix?

   **Expected:** Short questions are matched with longer passages. The model was trained to embed the two roles differently, so leaving out the prescribed prefix or input type lowers retrieval quality.

2. *Do:* Embed 200 passages in batches, store model name and dimension with them, and verify that all norms are 1 if you use the dot product.

   **Expected:** The norms are within 1e-3 of 1, and the metadata allows detecting a mismatched model later.

### Similarity measures

1. *Explain:* Why is a global similarity threshold of 0.8 fragile?

   **Expected:** Score ranges differ by model, language, query length and domain. Calibrate on labelled queries or use a reranker score or relative gap.

2. *Do:* Plot top-1 scores for answerable and unanswerable questions.

   **Expected:** The distributions overlap, which shows how many errors each threshold would cause.

## 2. Document ingestion

### Parsing documents

1. *Explain:* Why should you look at the extracted text before tuning retrieval?

   **Expected:** Broken reading order, lost tables or repeated footers make correct passages unfindable. No embedding model can compensate.

2. *Do:* Extract five varied PDFs and record one defect for each.

   **Expected:** The notes list, for example, merged columns, missing table structure or an empty scanned page with a proposed remedy.

### Chunking

1. *Explain:* What goes wrong with chunks that are too small or too large?

   **Expected:** Small chunks lose context, such as what "it" refers to. Large chunks mix topics, dilute the embedding and waste context tokens.

2. *Do:* Split a document by headings with a maximum of 300 tokens and prefix each chunk with its heading path.

   **Expected:** A chunk reads "Refunds > Digital goods: ..." and can be understood alone.

### Metadata and lifecycle

1. *Explain:* A policy changed yesterday, and the assistant still quotes the old one. Name three possible causes.

   **Expected:** The ingestion job did not run, the new version was added without removing the old chunks, or an answer cache was not invalidated.

2. *Do:* Update one document and prove that old chunks are gone and unchanged documents were not re-embedded.

   **Expected:** Counts and hashes show that only the changed document was processed.

## 3. Vector indexes and databases

### Vector indexes

1. *Explain:* What does "recall" mean for an approximate index, and how do you measure it?

   **Expected:** The share of true nearest neighbours that the index returns. Compare its results with exact search for a sample of queries.

2. *Do:* Compare exact search with an approximate index for 100,000 vectors: recall@10 and p95 latency.

   **Expected:** The table shows that raising the search effort increases recall and latency.

### Vector stores in practice

1. *Explain:* When is pgvector a better choice than a dedicated vector database?

   **Expected:** When PostgreSQL is already operated, data volume is moderate, and vectors must be joined, filtered, secured and updated transactionally with relational data.

2. *Apply:* Choose for: a notebook prototype, 300,000 chunks with tenant permissions in an existing PostgreSQL product, 800 million vectors with strict latency.

   **Expected:** FAISS or Chroma; pgvector; a distributed dedicated engine or managed service with quantisation.

## 4. Retrieval

### Search methods

1. *Explain:* Why does hybrid search usually beat vector search alone?

   **Expected:** Vectors capture paraphrases, and keywords capture exact names, codes and rare terms. Their errors differ, so fusion recovers results that either would miss.

2. *Do:* Fuse the rankings [a, b, c] and [c, a, d] with RRF and k = 60.

   **Expected:** a: 1/61 + 1/62 ≈ 0.0325; c: 1/63 + 1/61 ≈ 0.0323; b: 1/62 ≈ 0.0161; d: 1/63 ≈ 0.0159. The order is a, c, b, d.

### Reranking and context assembly

1. *Explain:* Why not use a cross-encoder for the whole collection?

   **Expected:** It processes each query-passage pair jointly, so its cost grows with the collection. Use it on the best 20 to 100 candidates from a fast first stage.

2. *Do:* Rerank 50 candidates to 5 and compare nDCG@5 or MRR before and after.

   **Expected:** Ranking metrics improve if the right passage was in the 50. Recall@50 is the ceiling.

### Advanced retrieval

1. *Explain:* A user asks "And for contractors?" after a question about leave. What must happen before retrieval?

   **Expected:** The follow-up must be rewritten into a standalone query such as "parental leave policy for contractors" using the conversation.

2. *Do:* Implement parent-child retrieval: search small chunks and return their section.

   **Expected:** The search hits a sentence, and the model receives the surrounding section once, even if several children match.

## 5. Generation with evidence

### Grounded generation

1. *Explain:* How do you verify a citation automatically?

   **Expected:** Check that the cited id was in the context, that the quoted text occurs in that passage, and for important claims run an entailment or judge check.

2. *Do:* Ask three questions whose answers are not in the collection.

   **Expected:** The system says that it cannot find the answer and names the closest sources instead of inventing.

## 6. Evaluation and operations

### Retrieval evaluation

1. *Explain:* Recall@10 is 0.95 and answers are still poor. Where do you look next?

   **Expected:** At ranking, context assembly and generation. The evidence is usually retrieved, so it may be placed badly, be diluted by noise or be ignored by the prompt or model.

2. *Do:* Compute recall@3 and reciprocal rank for relevant = {d2, d7} and results [d1, d7, d4].

   **Expected:** Recall@3 = 1/2; reciprocal rank = 1/2.

### RAG failure analysis

1. *Explain:* How do you find the failing stage for a wrong answer?

   **Expected:** Check in order: is the answer in the corpus, in the extracted text, in one understandable chunk, in the top-k candidates, in the final context, and finally used correctly in the answer.

2. *Do:* Classify 20 wrong answers by stage and choose the next improvement.

   **Expected:** A table with counts shows which stage deserves the work.

### RAG or something else

1. *Explain:* Users ask "How many open tickets do we have?". Why is RAG the wrong tool?

   **Expected:** It is an aggregation over structured data. Use a query or a tool, since top-k passages cannot count reliably.

2. *Apply:* Choose for: company tone of voice, yesterday's prices, one 40-page contract.

   **Expected:** Fine-tuning or examples; tool or database query; long context without an index.
