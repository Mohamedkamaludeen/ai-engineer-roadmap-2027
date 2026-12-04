# Validation answers — Module 18: AI System Design and Architecture

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Requirements and framing

### AI system requirements

1. *Explain:* Which five questions do you ask first when someone wants "an AI assistant for our customers"?

   **Expected:** Who uses it for which task, what happens if an answer is wrong, which data may be used, how many requests with which response time, and how we will know that it works.

2. *Do:* Write measurable requirements for an internal policy assistant.

   **Expected:** For example: at least 90% correct on 200 evaluation questions, abstention on at least 85% of unanswerable ones, first token under 2 s at p95, cost below 0.02 per question, permissions enforced without exception.

### Choosing the approach

1. *Explain:* Why should an architecture record the trigger for the next level of complexity?

   **Expected:** It allows starting simple without being accused of ignoring the future, and it replaces opinion with a measurable condition.

2. *Apply:* Choose an approach: route 40 types of requests; answer from 2 million documents with permissions; plan and execute refunds.

   **Expected:** Small classifier; RAG with filtered hybrid search; workflow with typed tools, limits and approvals.

## 2. Estimation

### Capacity and cost

1. *Explain:* Why present a cost estimate as a range with its main assumption?

   **Expected:** Token counts and traffic are uncertain. A range shows the risk, and naming the dominant assumption shows what to measure first.

2. *Do:* Estimate vector storage for 20 million chunks with 1024 dimensions in float32, and the effect of half precision.

   **Expected:** 20M × 1024 × 4 B ≈ 82 GB for raw vectors, 41 GB with float16, plus index overhead of often 30–100% and metadata.

### Latency budgets

1. *Explain:* A request calls five services in parallel, each with a 1% chance of being slow. How often is the request slow?

   **Expected:** 1 − 0.99⁵ ≈ 4.9%. Fan-out amplifies tail latency.

2. *Do:* Divide a budget of 2 seconds to the first token for a RAG answer.

   **Expected:** For example: gateway and authentication 50 ms, rewriting 250 ms, retrieval 150 ms, reranking 150 ms, prompt processing until first token 900 ms, reserve 500 ms.

## 3. Core architectures

### Data and RAG architecture

1. *Explain:* Why separate the offline and online path in a RAG architecture?

   **Expected:** They have different load, latency and failure behaviour. Ingestion can be slow, retried and scaled independently, while the online path must be fast and read only complete versions.

2. *Do:* Draw a RAG architecture with the path of a permission change.

   **Expected:** The diagram shows how a revoked right becomes effective in the index and cache, and within which time.

### Agent architecture

1. *Explain:* Why place a policy component between agent and tools?

   **Expected:** It enforces permissions, limits and approvals in one tested place, independent of prompts and models, and creates the audit log.

2. *Do:* Design the state machine of a refund agent.

   **Expected:** States such as collecting, proposed, waiting for approval, executing, completed, failed and handed over, with allowed transitions and timeouts.

### Inference and serving architecture

1. *Explain:* Why put a model gateway in front of all model calls in a larger company?

   **Expected:** One place for keys, quotas, routing, fallback, logging and policy, so that teams do not solve it differently and a model change does not touch every application.

2. *Do:* Decide for five features whether they are synchronous, streaming, queued or batch.

   **Expected:** Each choice names who waits, for how long and what happens on failure.

## 4. Quality attributes

### Scalability, availability and reliability

1. *Explain:* What is the availability of a chain of four required services with 99.9% each?

   **Expected:** 0.999⁴ ≈ 99.6%, about 2.9 hours of downtime per month. Optional components should fail without stopping the answer.

2. *Do:* Make a failure table for a RAG assistant.

   **Expected:** For each component: effect, detection, automatic reaction, message to the user.

### Security and multi-tenancy

1. *Explain:* Where can tenant data mix in an AI system, besides the database?

   **Expected:** In response and semantic caches, vector indexes, prompts with examples, long-term memory, logs and traces, evaluation sets, fine-tuned models and batch jobs.

2. *Do:* Choose an isolation level for 2,000 small tenants and 3 banks.

   **Expected:** Shared infrastructure with enforced tenant filters for the small ones; dedicated database, keys and possibly model capacity for the banks, with the same code.

## 5. Evaluation and operations by design

### Evaluation and monitoring architecture

1. *Explain:* Which components turn production failures into better releases?

   **Expected:** Traces with versions, sampling and review, a labelled dataset with an owner, a runner in CI, a gate, and a staged release.

2. *Do:* Add an evaluation path to an existing architecture diagram.

   **Expected:** It shows where samples are taken, who labels, where results are stored and which decision uses them.

### Trade-offs and communication

1. *Explain:* How do you present a trade-off well?

   **Expected:** Name two realistic options, the criteria that matter here, what each option costs, your recommendation and the fact that would change it.

2. *Do:* Explain one of your designs in five minutes to a non-technical listener.

   **Expected:** They can repeat the goal, the main risk and what happens if the system fails.

## 6. Interview scenarios

### Design scenarios

1. *Explain:* Which structure do you follow in a system design interview?

   **Expected:** Clarify goal and constraints, estimate, propose a simple end-to-end design, go deep where the risk is, then discuss failure, evaluation, security, cost and evolution.

2. *Apply:* Solve one scenario in 45 minutes and score yourself with the rubric in the practice section.

   **Expected:** At least 3 of 4 points in each dimension, with estimates, evaluation and failure behaviour clearly present.
