# Answer key — Module 18: AI System Design and Architecture

## Question 1: B

*Which requirement for an AI assistant is measurable?*

Without a measurable target, you cannot choose a model, stop optimising or accept the result.

- **A** is wrong. It sounds concrete but names no test, number or judge.
- **B** is correct. It names target, set and method.
- **C** is wrong. There is no threshold.
- **D** is wrong. It cannot be tested.

## Question 2: C

*A stakeholder demands 100% correct answers from an LLM feature. What is the most useful response?*

Often the generated text can be flexible while amounts, dates and actions are deterministic.

- **A** is wrong. A suitable design may still create value.
- **B** is wrong. It is not possible to guarantee.
- **C** is correct. Some parts can be exact, and others need controlled risk.
- **D** is wrong. It does not ensure correctness.

## Question 3: A

*Which fact should influence the architecture most at the beginning?*

The cost of errors determines autonomy, evaluation effort and fallback.

- **A** is correct. It decides about human review, evidence, scope and release.
- **B** is wrong. It is a secondary decision.
- **C** is wrong. It is irrelevant.
- **D** is wrong. It says nothing about your need.

## Question 4: B

*2 million questions per month use 3,000 input and 400 output tokens at 0.50 and 2.00 per million. What is the monthly token cost?*

Practise this until you can do it in a discussion without a calculator.

- **A** is wrong. It does not match the calculation.
- **B** is correct. Input 6,000 M × 0.50 = 3,000; output 800 M × 2.00 = 1,600.
- **C** is wrong. It contains only the output.
- **D** is wrong. It is wrong by a factor of ten.

## Question 5: B

*30 requests per second arrive, and each takes 4 seconds on a server that handles 20 sequences at once. How many servers do you need at 75% target utilisation, without spares?*

Add capacity for failures and consider the start time of new servers.

- **A** is wrong. It plans for 100% utilisation.
- **B** is correct. Concurrency 120; 20 × 0.75 = 15 per server; 120 / 15 = 8.
- **C** is wrong. It is far too small.
- **D** is wrong. It ignores concurrency.

## Question 6: D

*Your design calls 10 independent services in parallel, each with p99 = 1 s and a typical 100 ms. What fraction of requests will wait for at least one slow call?*

Reduce fan-out, set timeouts with partial results, or send hedged requests for idempotent reads.

- **A** is wrong. This is the value for one service.
- **B** is wrong. Fan-out increases the probability.
- **C** is wrong. It is far too high.
- **D** is correct. 1 − 0.99¹⁰ ≈ 9.6%.

## Question 7: D

*Which measure usually reduces time to first token most in a RAG system with a 12,000-token prompt?*

Separate the phases in your traces before you optimise.

- **A** is wrong. A single request does not become faster.
- **B** is wrong. It only hides the delay.
- **C** is wrong. It changes the end, not the beginning.
- **D** is correct. Prompt processing dominates the time to the first token.

## Question 8: D

*Why should ingestion and question answering be separate paths?*

The online path reads only complete, published versions.

- **A** is wrong. Permissions must be captured during ingestion too.
- **B** is wrong. They do not.
- **C** is wrong. They do not limit it.
- **D** is correct. A slow import must not block answers.

## Question 9: B

*An employee loses access to a project at 10:00. At 14:00 the assistant still quotes its documents. Which design decision is responsible?*

Define a maximum delay for revocation, and check critical sources against the live system before use.

- **A** is wrong. It knows only what it receives.
- **B** is correct. The copy is outdated.
- **C** is wrong. It does not affect permissions.
- **D** is wrong. It knows only what it receives in the request.

## Question 10: A

*What is the main reason for a durable workflow instead of one long HTTP request for an agent that runs 20 minutes?*

The client receives a task id and follows progress through events or polling.

- **A** is correct. A connection cannot provide this.
- **B** is wrong. They are not.
- **C** is wrong. Token use depends on the context design and not on the runtime.
- **D** is wrong. It can.

## Question 11: B

*Why should a tool gateway check an agent's action even though the prompt contains the rules?*

In the review, ask for each rule: where is the line of code that enforces it?

- **A** is wrong. Tools still need authentication.
- **B** is correct. Only the second one is reliable.
- **C** is wrong. It does not.
- **D** is wrong. They are, but they are not enforcement.

## Question 12: C

*Four required services each have 99.9% availability. What is the approximate availability of the whole chain?*

Make parts optional: if the reranker fails, continue with the original order.

- **A** is wrong. It is too pessimistic.
- **B** is wrong. A chain is not better than its parts.
- **C** is correct. 0.999 to the power 4.
- **D** is wrong. It applies to a single service.

## Question 13: C

*A semantic cache is shared by all tenants to save cost. What is the most serious design problem?*

Include tenant and permission scope in the key, or cache only public content.

- **A** is wrong. A hit is faster.
- **B** is wrong. It is an efficiency issue and not the serious problem.
- **C** is correct. The cache ignores the trust boundary.
- **D** is wrong. This is normal.

## Question 14: D

*2,000 small tenants and 3 banks use the same product. Which isolation strategy is the most reasonable?*

Keep one code base with a configurable isolation level.

- **A** is wrong. Cost and operation would explode; isolation levels can differ.
- **B** is wrong. It ignores the business.
- **C** is wrong. It leaks data.
- **D** is correct. It matches isolation to risk and contract.

## Question 15: C

*One tenant's batch job uses the entire model quota and others get errors. Which mechanism is missing?*

Separate interactive and batch traffic with priorities as well.

- **A** is wrong. The same tenant could use that up as well.
- **B** is wrong. It increases the use.
- **C** is correct. They limit the effect of one customer.
- **D** is wrong. It is irrelevant.

## Question 16: B

*When should evaluation appear in the architecture?*

A diagram without an evaluation path is incomplete.

- **A** is wrong. Without it, nobody can decide whether the pilot may start or was successful.
- **B** is correct. It determines whether the system can be released.
- **C** is wrong. Feedback is incomplete and late.
- **D** is wrong. Then it is never built.

## Question 17: B

*Two designs meet the quality target. A costs 9,000 per month and can be built in 3 weeks; B costs 4,000 and needs 4 months and GPU operation. Which argument is the most convincing for A?*

Show the break-even: 5,000 saved per month must repay the building and operating effort.

- **A** is wrong. Fame is not a criterion.
- **B** is correct. It considers time, risk and reversibility.
- **C** is wrong. It is possible and has a cost.
- **D** is wrong. It ignores the effort, the delay and the uncertainty about volume.

## Question 18: A

*What should you do first in an AI system design interview?*

Say your assumptions aloud, and confirm the most important ones.

- **A** is correct. The right design depends on them.
- **B** is wrong. It is premature.
- **C** is wrong. The right components depend on the answers.
- **D** is wrong. The interview is about the design.

## Question 19: D

*The interviewer says: "Now traffic is 100 times higher." What shows senior judgement?*

Typical first limits are model quota or GPU capacity, then database connections and cost per request.

- **A** is wrong. GPUs, quotas and databases have limits.
- **B** is wrong. Change is part of the exercise.
- **C** is wrong. It adds risk without analysis.
- **D** is correct. It is targeted and proportionate.
