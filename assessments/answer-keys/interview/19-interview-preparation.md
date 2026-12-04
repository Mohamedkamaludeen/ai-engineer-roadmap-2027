# Interview answers — Module 19: AI Engineer Interview and Career Preparation

## 1. Why do you want to move from senior software engineering to AI engineering?

**Short answer (what must be in the first 30 seconds):** Connect a real interest with your strengths and show what you have already done.

**Detailed answer:** A good answer names a problem that attracted you, shows continuity (reliable systems, users, architecture), and proves commitment with finished projects. Avoid hype and avoid speaking badly of your current work. Mention what you still want to learn, because it makes the rest credible.

**Be ready for:** What surprised you while learning? What would you not like about this job? Why not data science?

## 2. Walk me through your strongest AI project.

**Short answer (what must be in the first 30 seconds):** Problem, users, constraints, architecture in three sentences, the hardest decision, results with numbers, limits, next step.

**Detailed answer:** Prepare a version for two minutes and one for fifteen. Start with the problem and not with the technology. Explain one trade-off in depth, show the evaluation, and say what you would change. Know the details: dataset size, chunking, model, cost per request, p95, main failure types.

**Be ready for:** How do you know it works? What was the most expensive mistake? What did you do yourself?

## 3. Implement top-k retrieval with cosine similarity and discuss how to scale it.

**Short answer (what must be in the first 30 seconds):** Normalise, multiply matrix by vector, take the top k with partition. Scale with batching, approximate indexes, filters and sharding.

**Detailed answer:** In NumPy: `scores = X @ q; idx = np.argpartition(-scores, k)[:k]; idx = idx[np.argsort(-scores[idx])]`. The cost is O(nd) for the scores. Discuss memory, data types, pre-filtering, and measuring recall when moving to an approximate index. Mention edge cases: k larger than n, zero vectors and ties.

**Be ready for:** What is the complexity of argpartition? How do you add a tenant filter? When is brute force fine?

## 4. Explain a p-value and an A/B test result to a product manager.

**Short answer (what must be in the first 30 seconds):** The p-value says how surprising the data would be if nothing had changed. Combine it with effect size, interval and cost for a decision.

**Detailed answer:** Say: "If both versions were equal, we would see a difference this large in about 3 of 100 tests." Then show the interval for the effect and translate it into users or money. Warn about stopping early and testing many variants. End with a recommendation and its risk.

**Be ready for:** What do you say for p = 0.2? What is the minimum detectable effect? How do you treat segments?

## 5. What is the difference between evaluating a model and evaluating a product?

**Short answer (what must be in the first 30 seconds):** A model is tested on tasks. A product is tested by whether users reach their goal safely at acceptable cost and time.

**Detailed answer:** Good model scores can meet a bad interface, missing data or the wrong problem. I use component metrics to find causes and outcome metrics to decide. For example, an answer can be correct and too late, or helpful but not trusted because sources are missing.

**Be ready for:** Give an example of a conflict between them. Which metric would you show the CEO? How do you connect both?

## 6. Costs of your LLM feature increased tenfold overnight. Talk me through it.

**Short answer (what must be in the first 30 seconds):** Limit, measure by dimension, find the change, fix, prevent.

**Detailed answer:** First I set an emergency limit per tenant or feature, so that the bill stops growing. Then I group usage by feature, tenant, model and release, and compare requests with tokens per request. Typical causes are a retry loop, an agent without limit, a prompt that suddenly includes large data, a disabled cache, or abuse. After the fix, I add an alert for cost per hour and a hard limit in code.

**Be ready for:** Which of these do you check first? Whom do you inform? How do you recover the money?

## 7. Design interview warm-up: what are your first ten minutes?

**Short answer (what must be in the first 30 seconds):** Clarify the goal, users, scale, data, quality, latency, cost of errors and constraints; state assumptions; estimate; propose the simplest complete design.

**Detailed answer:** I write requirements and non-goals visibly, calculate volume and tokens roughly, and draw one path from user to answer. Then I ask which part the interviewer wants to explore, while naming the part that I consider the riskiest. This shows priorities and gives them control.

**Be ready for:** What if they answer "you decide"? How precise are estimates? What do you leave out?

## 8. Tell me about a time you decided not to use AI.

**Short answer (what must be in the first 30 seconds):** Describe the problem, the simpler alternative, the reasoning with numbers, and the result.

**Detailed answer:** This question tests judgement. Good examples: a rule or a database query solved it, error cost was too high, there was no data, or a process change removed the problem. Show respect for the person who proposed AI and explain how you communicated the decision.

**Be ready for:** How did they react? What would have changed your mind? Was it the right decision in hindsight?

## 9. How would you explain the biggest weakness of your own RAG or agent project?

**Short answer (what must be in the first 30 seconds):** Name it precisely, with its effect, how you measured it, and what you would do about it.

**Detailed answer:** Example: "Questions that need several documents reach only 58% correctness against 89% for simple ones. I know this because I separate the test set by type. I would add question decomposition for this type and expect 2 seconds more latency." Knowing the weakness in numbers is more convincing than claiming there is none.

**Be ready for:** Why have you not fixed it? What would it cost? Would you release it like this?

## 10. Which questions do you ask the interviewer?

**Short answer (what must be in the first 30 seconds):** Questions about problems, success after six months, evaluation, data access, responsibility in production, team structure and how decisions are made.

**Detailed answer:** Good questions show how you think: "How do you know today whether your AI feature works?", "Who is called at night?", "Which project did you stop, and why?" The answers also protect you from a role without data, support or realistic expectations.

**Be ready for:** What is a warning sign for you? How do you ask about budget? What do you ask a future colleague?
