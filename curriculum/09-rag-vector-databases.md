# Module 09 — Embeddings, Vector Databases and RAG

Build retrieval-augmented generation that people can trust: ingestion, chunking, indexing, hybrid search, reranking, grounded answers with verifiable citations, and evaluation that tells you which stage failed.

**Stage:** AI Application Engineer · **Milestone:** You can build, measure and debug a RAG system stage by stage, and explain each design choice with numbers.

## Learning objectives

- Choose and use embedding models correctly, including prefixes, normalisation and versioning
- Design an ingestion pipeline that handles real documents, updates and deletions
- Compare exact and approximate indexes, and select a vector store by operating needs
- Combine keyword, vector and metadata retrieval with fusion and reranking
- Assemble context and generate grounded answers with citations and honest abstention
- Evaluate retrieval separately from generation and attribute failures to a stage

## Prerequisites

- Module 07: embeddings, context windows and hallucination
- Module 08: structured output, context engineering and injection awareness
- Module 03: data pipelines, idempotency and versioning

## What changes for a software engineer

**You can reuse:**

- Search relevance, inverted indexes and pagination resemble work you may have done with Elasticsearch or OpenSearch
- Ingestion is an event-driven pipeline with the usual concerns: retries, ordering and backfills
- Tenant isolation and row-level permissions must extend to retrieval

**You need to extend:**

- Relevance is graded and needs labelled queries; "it returned something" is not a test
- A changed embedding model is a full data migration
- Retrieved text is untrusted input to the model

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Embeddings for retrieval

*Retrieval quality starts with using the right embedding model in the right way.*

#### Embedding models `Core`

- [ ] Embedding models
- [ ] Training for retrieval with query and passage pairs
- [ ] Symmetric vs asymmetric search
- [ ] Embedding generation in batches
- [ ] Query and document prefixes or input types
- [ ] Maximum input length and silent truncation
- [ ] Normalisation
- [ ] Dimensions and shortening
- [ ] Multilingual and domain models
- [ ] Choosing with your own queries, not leaderboards
- [ ] Cost of re-embedding
- [ ] Fine-tuning an embedding model `Advanced`

**Validate yourself:**

1. *Explain:* What is asymmetric search, and why do some models need a query prefix?
2. *Do:* Embed 200 passages in batches, store model name and dimension with them, and verify that all norms are 1 if you use the dot product.

#### Similarity measures `Core`

- [ ] Vector similarity
- [ ] Cosine similarity
- [ ] Euclidean distance
- [ ] Dot product
- [ ] Matching the index metric to the model
- [ ] Scores are not probabilities
- [ ] Thresholds and abstention
- [ ] Score distributions per query

**Validate yourself:**

1. *Explain:* Why is a global similarity threshold of 0.8 fragile?
2. *Do:* Plot top-1 scores for answerable and unanswerable questions.

### 2. Document ingestion

*Most RAG failures are ingestion failures: the answer never made it into the index in a usable form.*

#### Parsing documents `Core`

- [ ] Document ingestion
- [ ] Text extraction
- [ ] HTML and Markdown parsing
- [ ] PDF processing
- [ ] Digital vs scanned PDFs
- [ ] Reading order in multi-column layouts
- [ ] Tables
- [ ] Headers, footers and boilerplate removal
- [ ] OCR when needed
- [ ] Vision models for complex pages `Important`
- [ ] Office formats and email
- [ ] Preserving headings and structure
- [ ] Detecting extraction failures
- [ ] Language detection

**Validate yourself:**

1. *Explain:* Why should you look at the extracted text before tuning retrieval?
2. *Do:* Extract five varied PDFs and record one defect for each.

#### Chunking `Core`

- [ ] Chunking
- [ ] Chunk size
- [ ] Chunk overlap
- [ ] Fixed-size vs structure-aware splitting
- [ ] Recursive splitting
- [ ] Sentence boundaries
- [ ] Keeping headings with content
- [ ] Tables and code as units
- [ ] Semantic chunking `Important`
- [ ] Contextual chunk descriptions `Important`
- [ ] Small chunks for search, larger for reading
- [ ] Chunk identifiers and positions
- [ ] Measuring the effect of chunking

**Validate yourself:**

1. *Explain:* What goes wrong with chunks that are too small or too large?
2. *Do:* Split a document by headings with a maximum of 300 tokens and prefix each chunk with its heading path.

#### Metadata and lifecycle `Core`

- [ ] Metadata design: source, section, page, date, version, language, permissions
- [ ] Stable document and chunk ids
- [ ] Content hashing
- [ ] Incremental updates
- [ ] Deletions and tombstones
- [ ] Replacing a document atomically
- [ ] Re-embedding with index versions
- [ ] Access control lists at chunk level
- [ ] Freshness monitoring
- [ ] Provenance for citations

**Validate yourself:**

1. *Explain:* A policy changed yesterday, and the assistant still quotes the old one. Name three possible causes.
2. *Do:* Update one document and prove that old chunks are gone and unchanged documents were not re-embedded.

### 3. Vector indexes and databases

*Choose the index for recall, latency, memory and filtering. Choose the database for operations.*

#### Vector indexes `Core`

- [ ] Exact (flat) search
- [ ] Approximate nearest neighbours
- [ ] Vector indexes
- [ ] HNSW graphs
- [ ] IVF clustering
- [ ] Product quantisation `Important`
- [ ] Recall vs latency
- [ ] Index parameters (M, ef, nlist, nprobe)
- [ ] Build time and memory
- [ ] Filtered search difficulties
- [ ] Binary and scalar quantisation with rescoring `Important`
- [ ] Measuring ANN recall against exact search
- [ ] When brute force is enough

**Validate yourself:**

1. *Explain:* What does "recall" mean for an approximate index, and how do you measure it?
2. *Do:* Compare exact search with an approximate index for 100,000 vectors: recall@10 and p95 latency.

#### Vector stores in practice `Core`

- [ ] FAISS as a library
- [ ] Chroma for development and small services
- [ ] pgvector in PostgreSQL
- [ ] Pinecone as a managed service
- [ ] Qdrant, Weaviate and Milvus
- [ ] OpenSearch and Elasticsearch with vectors
- [ ] Cloud-native vector search
- [ ] Namespaces and multi-tenancy
- [ ] Transactions with business data
- [ ] Backup and restore
- [ ] Cost model
- [ ] Migration and export
- [ ] Selection criteria

**Validate yourself:**

1. *Explain:* When is pgvector a better choice than a dedicated vector database?
2. *Apply:* Choose for: a notebook prototype, 300,000 chunks with tenant permissions in an existing PostgreSQL product, 800 million vectors with strict latency.

### 4. Retrieval

*Retrieve broadly and cheaply, then rank precisely. Each step should have its own metric.*

#### Search methods `Core`

- [ ] Retrieval
- [ ] Top-k retrieval
- [ ] Semantic search
- [ ] Keyword search
- [ ] BM25
- [ ] Inverted indexes
- [ ] Hybrid search
- [ ] Reciprocal rank fusion
- [ ] Weighted score fusion and normalisation
- [ ] Learned sparse retrieval `Advanced`
- [ ] Metadata filtering
- [ ] Pre-filtering vs post-filtering
- [ ] Diversity and duplicate removal (MMR) `Important`

**Validate yourself:**

1. *Explain:* Why does hybrid search usually beat vector search alone?
2. *Do:* Fuse the rankings [a, b, c] and [c, a, d] with RRF and k = 60.

#### Reranking and context assembly `Core`

- [ ] Reranking
- [ ] Bi-encoders vs cross-encoders
- [ ] LLM rerankers `Important`
- [ ] Candidate count vs latency
- [ ] Context assembly
- [ ] Ordering passages
- [ ] Merging adjacent chunks
- [ ] Token budget
- [ ] Removing near-duplicates
- [ ] Labelling sources for citation
- [ ] Context compression `Important`

**Validate yourself:**

1. *Explain:* Why not use a cross-encoder for the whole collection?
2. *Do:* Rerank 50 candidates to 5 and compare nDCG@5 or MRR before and after.

#### Advanced retrieval `Important`

- [ ] Advanced RAG
- [ ] Query rewriting with conversation history
- [ ] Query expansion
- [ ] Multi-query retrieval
- [ ] Hypothetical document embeddings
- [ ] Query decomposition for multi-part questions
- [ ] Parent-child retrieval
- [ ] Sentence-window retrieval
- [ ] Routing between indexes
- [ ] Text-to-SQL for structured questions
- [ ] Self-correcting retrieval `Advanced`
- [ ] Graph-based retrieval (see Module 17) `Advanced`
- [ ] Latency cost of each extra step

**Validate yourself:**

1. *Explain:* A user asks "And for contractors?" after a question about leave. What must happen before retrieval?
2. *Do:* Implement parent-child retrieval: search small chunks and return their section.

### 5. Generation with evidence

*An answer is only useful if the reader can check it and the system knows when to stay silent.*

#### Grounded generation `Core`

- [ ] RAG architecture end to end
- [ ] Grounded generation
- [ ] Instructions for using sources only
- [ ] Citation generation
- [ ] Verifying citations in code
- [ ] Handling conflicting sources
- [ ] Preferring recent or authoritative versions
- [ ] Abstention when evidence is missing
- [ ] Separating quotation from inference
- [ ] Showing sources in the interface
- [ ] Streaming with citations `Important`
- [ ] Injection through retrieved documents

**Validate yourself:**

1. *Explain:* How do you verify a citation automatically?
2. *Do:* Ask three questions whose answers are not in the collection.

### 6. Evaluation and operations

*Without stage-level measurement, RAG improvement is guesswork.*

#### Retrieval evaluation `Core`

- [ ] Retrieval evaluation
- [ ] Building a labelled query set
- [ ] Recall@k
- [ ] Precision@k
- [ ] Mean reciprocal rank
- [ ] nDCG `Important`
- [ ] Synthetic questions and their bias
- [ ] Including unanswerable and ambiguous queries
- [ ] Context precision and context recall
- [ ] Evaluating generation separately
- [ ] Comparing configurations fairly

**Validate yourself:**

1. *Explain:* Recall@10 is 0.95 and answers are still poor. Where do you look next?
2. *Do:* Compute recall@3 and reciprocal rank for relevant = {d2, d7} and results [d1, d7, d4].

#### RAG failure analysis `Core`

- [ ] RAG failure analysis
- [ ] Missing content
- [ ] Extraction errors
- [ ] Chunking errors
- [ ] Not retrieved
- [ ] Ranked too low
- [ ] Lost in context
- [ ] Wrong or incomplete generation
- [ ] Outdated or duplicate sources
- [ ] Failure taxonomy and counts
- [ ] Trace view of a request
- [ ] Logging queries without results
- [ ] Feedback loop into the test set

**Validate yourself:**

1. *Explain:* How do you find the failing stage for a wrong answer?
2. *Do:* Classify 20 wrong answers by stage and choose the next improvement.

#### RAG or something else `Important`

- [ ] RAG vs long context
- [ ] RAG vs fine-tuning
- [ ] RAG vs search results without generation
- [ ] RAG vs structured queries
- [ ] Multi-tenant RAG
- [ ] Cost and latency budget
- [ ] Scaling ingestion
- [ ] Permission-aware retrieval
- [ ] When the content itself must be improved

**Validate yourself:**

1. *Explain:* Users ask "How many open tickets do we have?". Why is RAG the wrong tool?
2. *Apply:* Choose for: company tone of voice, yesterday's prices, one 40-page contract.

## Practical exercises

- Build the smallest possible RAG system without a framework: files, chunks, embeddings, search, prompt
- Label 30 question and passage pairs from your own documents and measure recall@5 for three chunk sizes
- Compare keyword, vector and hybrid retrieval on queries with names, codes and paraphrases
- Break the system with outdated, contradictory and malicious documents, and record the behaviour
- Build Project 08 (Document Q&A with RAG) and Project 09 (RAG Evaluation System)

## Assessments

- Multiple choice (19 questions): `assessments/mcq/09-rag-vector-databases.md`
- Interview questions (10): `assessments/interview/09-rag-vector-databases.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/09-rag-vector-databases.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/09-rag-vector-databases.md`

## Related projects

- Project 08 — Document Q&A with RAG: Company Handbook: `projects/08-rag-application/README.md`

## Completion criteria

- [ ] All 161 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 28 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can build, measure and debug a RAG system stage by stage, and explain each design choice with numbers.
