# Interview answers — Module 09: Embeddings, Vector Databases and RAG

## 1. Describe a RAG system from document to answer.

**Short answer (what must be in the first 30 seconds):** Offline: parse, clean, chunk, add metadata, embed and index. Online: rewrite the query, apply permissions, retrieve with hybrid search, rerank, assemble context, generate with citations, verify.

**Detailed answer:** Each stage has an input, an output and a metric. I keep stable ids from document to citation, so that every statement can be traced. The index is a derived store that can be rebuilt. Online steps share a latency budget, for example 50 ms retrieval, 150 ms reranking and the rest for the first token.

**Be ready for:** Which stage fails most often? Where do you enforce permissions? What do you log?

## 2. How do you choose a chunking strategy?

**Short answer (what must be in the first 30 seconds):** Start with structure-aware chunks of a few hundred tokens with headings attached, then measure recall and answer quality on labelled questions.

**Detailed answer:** Documents with clear headings should be split by section, with large sections divided at paragraphs. Tables, code and lists remain whole when possible. Overlap helps when no structure exists. Separating search units from reading units, as in parent-child retrieval, often beats tuning a single size. Different document types can have different strategies.

**Be ready for:** When does overlap hurt? How do you handle tables? How do you compare strategies fairly?

## 3. Why hybrid search, and how do you combine the results?

**Short answer (what must be in the first 30 seconds):** Keyword and vector search fail on different queries. Combine them with reciprocal rank fusion or calibrated weights, then rerank.

**Detailed answer:** RRF uses positions, so incompatible score scales do not matter. Weighted fusion can be better after normalisation and tuning on labelled data. I check query classes separately: identifiers, names, paraphrases and multilingual queries. If one class dominates, routing can be simpler than fusion.

**Be ready for:** What is BM25's saturation? How do you treat languages without spaces? When would you drop vectors?

## 4. How do you evaluate RAG?

**Short answer (what must be in the first 30 seconds):** Evaluate retrieval with labelled passages (recall@k, MRR, nDCG), generation with faithfulness, correctness and abstention, and the whole with user outcomes.

**Detailed answer:** I build a set of real questions, mark the supporting passages and include unanswerable, ambiguous and permission-sensitive ones. Component metrics tell me where to work, and end-to-end metrics tell me whether it mattered. LLM judges are calibrated against human labels. In production, I sample conversations and follow "no answer" rates and source clicks.

**Be ready for:** How many questions do you need? What are the weaknesses of synthetic questions? How do you avoid overfitting the set?

## 5. Answers are wrong in 20% of cases. How do you find the cause?

**Short answer (what must be in the first 30 seconds):** Classify failures by stage: not in corpus, badly extracted, badly chunked, not retrieved, ranked low, lost in context, or badly generated.

**Detailed answer:** I take about 50 failures and check the stages in order with traces. A quick diagnostic is to give the model the correct passage by hand. If the answer becomes right, retrieval is at fault, and otherwise generation is. The counts define the order of work. Often content problems dominate: missing, outdated or contradictory documents that no algorithm can repair.

**Be ready for:** Which fixes are cheapest? How do you prevent regressions? What if the labels are wrong?

## 6. Compare FAISS, pgvector and a managed vector database.

**Short answer (what must be in the first 30 seconds):** FAISS is a library without a server. pgvector adds vectors to PostgreSQL. A managed service offers scale and operations for money and less control.

**Detailed answer:** FAISS suits research, offline jobs or embedded read-only indexes, but you build persistence, updates and filtering. pgvector gives transactions, joins, backups and row-level security in a system many teams already run, and it handles moderate scale well. Managed or dedicated engines suit very large or write-heavy collections with strict latency and advanced filters. I decide by scale, filters, consistency, team skills and exit cost.

**Be ready for:** How do you migrate between them? What does the index cost in memory? How do you back it up?

## 7. How do you implement document-level permissions in RAG?

**Short answer (what must be in the first 30 seconds):** Filter before or during retrieval with the user's current permissions, never rely on the prompt, and test for leaks.

**Detailed answer:** Chunks carry the access list or a group id, copied from the source system. At query time, the service resolves the user's groups and applies the filter in the search engine. Permission changes must reach the index quickly, or be checked again against the source for the final candidates. Caches, logs, summaries and evaluation sets must follow the same rules. Isolation by partition per tenant limits the effect of mistakes.

**Be ready for:** What happens when a user leaves a group? How do you test it? What about shared answers in a cache?

## 8. You must change the embedding model for 30 million chunks in production. Plan it.

**Short answer (what must be in the first 30 seconds):** Build a second index in parallel, compare quality, switch by flag, and keep the old one for rollback.

**Detailed answer:** First prove the benefit on the evaluation set. Estimate cost and time, respect rate limits, and make the job resumable with ids and hashes. Write new documents to both indexes during the migration. Compare results in shadow mode, then switch queries together with the matching query encoder, since the two belong together. Delete the old index after a defined period. Thresholds and reranker settings must be recalibrated.

**Be ready for:** How do you avoid mixed vectors? Could you migrate only part of the data? What does it cost?

## 9. When is RAG the wrong solution?

**Short answer (what must be in the first 30 seconds):** For aggregations over structured data, for style or format adaptation, for tiny corpora that fit the context, and when the content itself is missing or wrong.

**Detailed answer:** Counting and filtering need queries or tools. Tone and format are a matter of examples or fine-tuning. One contract can be read as a whole. If experts disagree about the truth, the first step is content work. Sometimes a good search page with highlighted passages is safer and better than generated answers.

**Be ready for:** How do you combine RAG with SQL? What do you say if a customer asks for "RAG"? When does long context win?

## 10. How do you make RAG fast?

**Short answer (what must be in the first 30 seconds):** Measure each stage, run searches in parallel, limit reranking candidates, reduce context tokens, cache safely and stream.

**Detailed answer:** The time to first token usually depends on prompt length and the number of model calls before the answer. Query rewriting can use a small model or be skipped for standalone questions. Embedding the query and keyword search can run in parallel. A reranker on GPU with 30 candidates may take tens of milliseconds and on CPU hundreds. Prefix caching helps with stable instructions.

**Be ready for:** What do you cut first? How do you treat slow dependencies? What is an acceptable p95?
