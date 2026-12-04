# Interview answers — Module 20: Portfolio and Capstone

## 1. Which of your projects are you most proud of, and what does it prove?

**Short answer (what must be in the first 30 seconds):** Name the claim, the evidence and the difficult decision.

**Detailed answer:** Connect the project to the job: "It proves that I can build retrieval with permissions and measure it." Then give two numbers and one mistake that taught you something. Pride should come from the solution of a hard problem and not from the number of features.

**Be ready for:** What would you remove? Who used it? How long did it take?

## 2. Give an overview of your capstone in three minutes.

**Short answer (what must be in the first 30 seconds):** Users and problem, main flow, three key decisions, results, limits.

**Detailed answer:** Draw the main path from request to answer, mark the trust boundaries and the evaluation path. Mention quality, p95 and cost per request. Finish with the largest remaining weakness and what you would do with another month. Do not list technologies without a reason.

**Be ready for:** Why this database? What happens if the model fails? How do you deploy?

## 3. Defend your choice of vector store and retrieval method.

**Short answer (what must be in the first 30 seconds):** Start with scale, permissions, operation and measured recall, then name the alternative and the trigger for a change.

**Detailed answer:** For example: 180,000 chunks with relational permissions in PostgreSQL; exact search per tenant is fast enough; hybrid search improved recall@5 from 0.71 to 0.86 on 150 questions; a dedicated engine would make sense from about 20 million vectors or if p95 exceeds 200 ms. Numbers turn taste into a decision.

**Be ready for:** How did you label the questions? What about deletions? Which query type is still weak?

## 4. How did you evaluate your projects, and what did you change because of it?

**Short answer (what must be in the first 30 seconds):** Describe the dataset, metrics, a finding, the change and the effect.

**Detailed answer:** A convincing chain: 40 failures read → 35% caused by lost tables → new extraction → correctness on table questions from 41% to 78%, with cost unchanged. Also mention something that did not help. It shows that you follow evidence.

**Be ready for:** How do you know the labels are right? What did you stop doing? What remains unmeasured?

## 5. Your capstone must serve 100 times more users next month. What breaks first?

**Short answer (what must be in the first 30 seconds):** Use the load test: name the first limit with numbers, the immediate measure and the next limit.

**Detailed answer:** Often the model quota or cost comes first, then database connections, then the reranker. Calculate the new concurrency and cost, decide which features degrade, and separate short-term measures (quota, caching, limits) from structural ones (queue, replicas, smaller models). Mention what you would not change.

**Be ready for:** What does it cost? What would you tell users? How do you test before the date?

## 6. How do you handle security in your capstone?

**Short answer (what must be in the first 30 seconds):** Authentication, permission filter in retrieval, typed tools with checks, secrets outside the code, output rendering, limits and attack tests.

**Detailed answer:** Show the threat model and the tests: for example, 35 injection cases with effect-based checks, tenant isolation tests on database and cache, and a scan of dependencies and images. Admit what was not tested, for example distributed denial of service. Demonstrate one failed attack in the logs.

**Be ready for:** Which attack worried you most? What do you log? How do you rotate secrets?

## 7. What did you learn from the projects without generative AI?

**Short answer (what must be in the first 30 seconds):** Data quality, baselines, leakage, metrics and simple deployment, which remain valid for LLM systems.

**Detailed answer:** Give a concrete example: a suspiciously high score caused by leakage, or a threshold chosen by cost. Explain how this changed your LLM work, for example by always having a baseline and a time-based test.

**Be ready for:** When would you still use gradient boosting? What did you misjudge? How do you explain a prediction?

## 8. Tell me about an experiment that failed.

**Short answer (what must be in the first 30 seconds):** Hypothesis, method, result, what it changed.

**Detailed answer:** Example: an adapter did not beat the prompt. You explain the baselines, the interval, the cost and the decision to keep the prompt. The learning could be about data quality or about testing the idea with 50 examples before collecting 500.

**Be ready for:** How did you recognise the failure? What would make you try again? How much did it cost?

## 9. How do you keep a portfolio current without rebuilding it each month?

**Short answer (what must be in the first 30 seconds):** Maintain few projects, keep evaluation and interfaces stable, update models through the test set, and archive the rest honestly.

**Detailed answer:** Automated dependency updates and a monthly evaluation run show whether something has broken. A note explains the state: maintained, finished or archived. New techniques go into an existing project if they improve a metric, which is more convincing than a new demo.

**Be ready for:** What do you archive? How do you handle provider changes? How do you show development over time?

## 10. What would you do differently if you built the capstone again with a team of four?

**Short answer (what must be in the first 30 seconds):** Change the cut of responsibilities, define contracts and evaluation first, and reduce scope.

**Detailed answer:** Describe workstreams: data and retrieval, application and agent, platform and security, evaluation and product. Interfaces are defined with examples and fakes, so that people can work in parallel. The evaluation set is created in week one with users. You would remove one feature and add a weekly review of real conversations. Mention how you would mentor less experienced colleagues.

**Be ready for:** How do you split ownership? Which decisions stay with you? How do you keep quality equal?
