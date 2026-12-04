# Interview answers — Module 18: AI System Design and Architecture

## 1. Design a customer support assistant for an online shop with 3 million customers. It answers questions and can change orders.

**Short answer (what must be in the first 30 seconds):** Clarify scope and risk. Use routing, RAG for policies, typed tools for order data, a policy gate for actions, hand-over to people, evaluation and staged release.

**Detailed answer:** Estimate: 40,000 conversations a day with 6 turns is about 2.8 requests per second on average and 10 at peak. Public questions use hybrid retrieval. Order facts come only from tools with the customer's identity. Changes use a state machine with confirmation and limits. A small model routes, and a larger one writes. Degraded mode: search results and contact form. Evaluation: 300 real cases by intent, action correctness at 100% on critical cases, and online resolution without repeated contact within 7 days.

**Be ready for:** How do you prevent wrong refunds? What happens during a model outage? How do you support Arabic?

## 2. Design enterprise search with answers over 30 million documents from 12 systems with permissions.

**Short answer (what must be in the first 30 seconds):** Connectors with change events, a normalised document model with access lists, hybrid index with filters, reranking, grounded answers, and strong attention to revocation and freshness.

**Detailed answer:** Permissions are the hardest part: group memberships are resolved at query time, and sensitive sources are checked again live. Storage: 30 million documents × 8 chunks = 240 million vectors; with 512 dimensions in 8-bit, about 123 GB plus the index, so a distributed engine. Freshness targets differ by source. Evaluation sets are built per department. Content logs follow the same permissions.

**Be ready for:** How do you handle a document that is in three systems? What do you do about 240 million chunks and cost? How do you roll out?

## 3. Design real-time moderation for a chat app with 20,000 messages per second.

**Short answer (what must be in the first 30 seconds):** A cascade: cheap rules and small classifiers for all messages, stronger models for uncertain cases, people for appeals and difficult topics.

**Detailed answer:** 20,000 per second exclude an LLM for each message. A small classifier at 5 ms on CPU or a shared GPU handles all; perhaps 2% go to a larger model asynchronously, which is 400 per second. Decisions depend on severity: block, limit, label or review. Latency budget is 50 ms inline. Policies differ by country and age. Evaluation covers recall for severe harm, false positives by language and dialect, and adversarial spelling. Appeals provide labels.

**Be ready for:** What happens during live events? How do you handle context over several messages? How do you protect moderators?

## 4. How do you turn "we want AI in our product" into requirements?

**Short answer (what must be in the first 30 seconds):** Ask for the user's job, the present process, the cost of errors, data, volume, and the decision that improves. Then define a measurable first result.

**Detailed answer:** I look for frequent, costly tasks in which a draft or suggestion is useful and errors can be noticed. Several ideas are compared by value, feasibility, data access and risk. The output is a one-page frame with users, scope, non-goals, quality target, baseline and stop criteria. Sometimes the result is a search improvement without any model.

**Be ready for:** How do you say no? Who must be in the room? What is a good pilot?

## 5. Show how you estimate the cost and capacity of an LLM feature in two minutes.

**Short answer (what must be in the first 30 seconds):** Users × uses × tokens gives volume; price gives cost; arrival rate × duration gives concurrency.

**Detailed answer:** Example: 50,000 daily users × 4 uses = 200,000 requests; × 2,500 input and 300 output tokens = 500 M and 60 M tokens a day; at 0.40 and 1.60 per million, this is 200 + 96 = about 300 a day or 9,000 a month. Peak is perhaps 3 times the average of 2.3 per second = 7 per second; × 4 s = 28 concurrent. I then name the most sensitive assumption, usually input length.

**Be ready for:** How does caching change it? What if 5% of users cause 60%? When does self-hosting make sense?

## 6. How do you design for provider or model failure?

**Short answer (what must be in the first 30 seconds):** Detect slowness and errors, stop calling early, use an evaluated alternative, degrade by capability, and practise it.

**Detailed answer:** Each feature has a defined minimum: perhaps search results without generated text. Fallback models are tested with the same evaluation, and tool support is declared. Requests share a deadline. State is stored outside, so that conversations continue. Dependencies on one region or account are considered. Drills in production-like conditions show whether the alternative really has quota.

**Be ready for:** How do you avoid switching back and forth? What about running conversations? How do you communicate it?

## 7. Design multi-tenancy for an AI platform.

**Short answer (what must be in the first 30 seconds):** Carry the tenant identity through all layers, enforce it in stores and caches, limit quotas, allocate cost, and offer isolation levels.

**Detailed answer:** The tenant comes from authentication and never from the prompt. Database row-level security, index partitions, cache keys, storage prefixes and log fields include it. Quotas protect against noisy neighbours. Large customers can have dedicated data stores, keys, regions or capacity with the same code. Tests try to cross the boundary on each path. Deleting a tenant is an automated process.

**Be ready for:** How do you do tenant-specific prompts? What do you share safely? How do you find leaks?

## 8. What does an evaluation architecture look like?

**Short answer (what must be in the first 30 seconds):** Versioned datasets, a runner, scorers, a result store, gates in CI, online sampling with review, and a path back into the datasets.

**Detailed answer:** The runner calls the same code as production. Scorers range from exact checks to calibrated judges and people. Results are stored by release manifest and slice. The gate reads defined thresholds. Online, traces are sampled by rule and randomly, reviewed in a small tool and turned into cases after removing personal data. An owner is responsible for the set as for a service.

**Be ready for:** How do you keep it cheap? How do you evaluate tools with side effects? What happens when the judge changes?

## 9. When is an agent architecture justified in a design?

**Short answer (what must be in the first 30 seconds):** When steps depend on findings, tools are available, results can be checked and mistakes are limited.

**Detailed answer:** I show the simpler alternative first, usually a workflow with one or two model decisions. If an agent remains useful, I add durable state, budgets, a policy gate, approvals, traces and tests in a simulated environment. I also describe how to lower autonomy again if quality is insufficient.

**Be ready for:** Where do you put the memory? How do you limit cost? What is the failure rate of long chains?

## 10. How do you compare two architectures and recommend one?

**Short answer (what must be in the first 30 seconds):** Define criteria from the requirements, compare realistic options with numbers, show uncertainty, recommend, and name the condition for changing the decision.

**Detailed answer:** Criteria might be time to first value, quality potential, cost at current and tenfold volume, operating effort, risk and reversibility. I test the most uncertain assumption with a short experiment rather than debating it. The record keeps rejected options with reasons, which saves future teams the same discussion.

**Be ready for:** How do you deal with strong opinions? What if the data is missing? How do you handle sunk cost?
