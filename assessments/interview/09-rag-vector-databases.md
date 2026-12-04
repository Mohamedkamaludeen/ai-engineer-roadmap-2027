# Interview questions — Module 09: Embeddings, Vector Databases and RAG

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/09-rag-vector-databases.md`

## 1. Describe a RAG system from document to answer.

*Beginner · Generation with evidence*

**Follow-up questions**

- Which stage fails most often?
- Where do you enforce permissions?
- What do you log?

**Scenario:** You have two weeks to build a first version for 5,000 HR documents. What do you include and what do you leave out?

## 2. How do you choose a chunking strategy?

*Intermediate · Document ingestion*

**Follow-up questions**

- When does overlap hurt?
- How do you handle tables?
- How do you compare strategies fairly?

**Scenario:** Legal contracts have definitions on page 2 that all later clauses depend on. How do you make chunks understandable?

## 3. Why hybrid search, and how do you combine the results?

*Intermediate · Retrieval*

**Follow-up questions**

- What is BM25's saturation?
- How do you treat languages without spaces?
- When would you drop vectors?

**Scenario:** Search for product codes works, and search for symptoms does not. What does this tell you, and what do you change?

## 4. How do you evaluate RAG?

*Intermediate · Evaluation and operations*

**Follow-up questions**

- How many questions do you need?
- What are the weaknesses of synthetic questions?
- How do you avoid overfitting the set?

**Scenario:** Stakeholders want one number for "RAG quality". What do you give them?

## 5. Answers are wrong in 20% of cases. How do you find the cause?

*Advanced · Evaluation and operations*

**Follow-up questions**

- Which fixes are cheapest?
- How do you prevent regressions?
- What if the labels are wrong?

**Scenario:** Half of the failures are questions about information that exists only in a colleague's head. What do you do?

## 6. Compare FAISS, pgvector and a managed vector database.

*Intermediate · Vector indexes and databases*

**Follow-up questions**

- How do you migrate between them?
- What does the index cost in memory?
- How do you back it up?

**Scenario:** Your pgvector table reaches 40 million rows and latency grows. List the measures before migrating.

## 7. How do you implement document-level permissions in RAG?

*Advanced · Generation with evidence*

**Follow-up questions**

- What happens when a user leaves a group?
- How do you test it?
- What about shared answers in a cache?

**Scenario:** An employee receives a salary figure from a confidential file. The filter exists. Where could it have been bypassed?

## 8. You must change the embedding model for 30 million chunks in production. Plan it.

*Advanced · Embeddings for retrieval*

**Follow-up questions**

- How do you avoid mixed vectors?
- Could you migrate only part of the data?
- What does it cost?

**Scenario:** Halfway through, the provider announces a newer model. Do you stop?

## 9. When is RAG the wrong solution?

*Intermediate · Generation with evidence*

**Follow-up questions**

- How do you combine RAG with SQL?
- What do you say if a customer asks for "RAG"?
- When does long context win?

**Scenario:** A customer wants a chatbot for 12 FAQ entries. What do you recommend?

## 10. How do you make RAG fast?

*Intermediate · Retrieval*

**Follow-up questions**

- What do you cut first?
- How do you treat slow dependencies?
- What is an acceptable p95?

**Scenario:** p95 is 11 seconds: rewrite 2 s, retrieval 0.4 s, reranker 3.1 s, generation 5.5 s. Propose the order of work.
