# Interview answers — Module 13: AI Evaluation and Quality Engineering

## 1. How is testing an AI feature different from testing normal software?

**Short answer (what must be in the first 30 seconds):** Outputs vary and correctness is often graded, so you measure rates against criteria on a dataset, in addition to ordinary tests for deterministic parts.

**Detailed answer:** In normal software, a failed assertion is a bug. Here, a single failure may be acceptable and a pass may be luck. I separate layers: unit tests with fake models, contract tests for formats, evaluation sets for quality, and online monitoring. Release decisions use agreed thresholds with uncertainty and zero tolerance for critical cases.

**Be ready for:** What stays the same? How do you explain a 92% pass rate to a manager? Who defines correctness?

## 2. How do you create an evaluation dataset from nothing?

**Short answer (what must be in the first 30 seconds):** Interview users, collect real inputs, perform error analysis on early outputs, write 50 to 100 cases with criteria, add risky and unanswerable ones, and grow it from production.

**Detailed answer:** If there is no traffic, experts write realistic inputs and I vary them along dimensions such as user type, difficulty, language and topic. Synthetic cases fill gaps and are marked as such. Each case says why it exists. Labels are checked by a second person, and the set has a version and a change log.

**Be ready for:** How many cases are enough? How do you avoid writing only easy cases? Who owns it?

## 3. When do you trust an LLM as a judge?

**Short answer (what must be in the first 30 seconds):** When it is validated against human labels on held-out samples for exactly this criterion, with known error rates, and is checked again after changes.

**Detailed answer:** I define one binary criterion per judge and provide examples at the boundary. I measure how many good and bad outputs it recognises. Known biases are controlled through order swaps, length checks and a different model family. Where code can decide, such as format or a quoted source, I do not use a judge.

**Be ready for:** How many human labels do you need? What do you do if it finds only half of the failures? How do you correct the estimate for judge errors?

## 4. Which metrics do you use for RAG, and what do they tell you together?

**Short answer (what must be in the first 30 seconds):** Context recall and precision for retrieval; faithfulness, relevance and correctness for answers; citation and abstention quality for trust.

**Detailed answer:** Low recall means missing evidence. High recall and low faithfulness means that the model does not use it. High faithfulness and low correctness means the sources are wrong or outdated. Low relevance means that the answer misses the question. I look at them by query type and confirm with cases, because judge-based metrics are estimates.

**Be ready for:** Which need reference answers? How do you measure abstention? What is citation recall?

## 5. How do you decide whether model B is better than model A?

**Short answer (what must be in the first 30 seconds):** Same cases, paired comparison, repeated runs, intervals, slices, critical cases, cost and latency, with criteria fixed before.

**Detailed answer:** I define the minimum relevant difference and check whether the set can detect it. Then I look at cases where the models disagree, because they carry the information and show the type of change. If quality is equal within noise, cost, latency, data terms and stability decide. I finish with an online test, since offline criteria never cover everything.

**Be ready for:** What if they win in different slices? How do you handle sampling noise? What do you do about multiple comparisons?

## 6. How do you put AI evaluation into CI/CD?

**Short answer (what must be in the first 30 seconds):** Fast deterministic tests and a small critical evaluation on each change, a full run at night or before release, gates with clear rules, and stored results.

**Detailed answer:** The fast subset must be cheap and stable: critical cases, several runs, code checks. Prompt, model and parameter changes trigger it like code changes. Results are cached by input and version. The report shows improved and worsened cases. An override needs a named person and a reason. After release, canary metrics continue the same checks on live traffic.

**Be ready for:** How do you handle provider outages in CI? How long may it take? How do you stop people from ignoring it?

## 7. Explain error analysis and why you do it first.

**Short answer (what must be in the first 30 seconds):** Read real outputs, note what is wrong, group the notes and count. It shows what matters before choosing metrics or solutions.

**Detailed answer:** I sample traces across slices, describe the first error in each one in free text, and group until no new types appear. Often three types cause most failures and at least one is not a model problem at all. Every frequent type gets a check and an owner. Repeating this monthly keeps the evaluation connected with reality.

**Be ready for:** How many traces? Who should read them? When do you automate?

## 8. How do you evaluate safety without giving false confidence?

**Short answer (what must be in the first 30 seconds):** Define harms for the product, build attack and misuse sets, measure attack success and over-refusal, include human red teaming, and report the limits.

**Detailed answer:** Attackers adapt, so a fixed suite measures only known patterns. I combine automated variations with manual attempts and test the whole system including tools, since harm comes from actions. Results are stated as "x of n attempts succeeded under these conditions". Structural controls are tested separately, because they must hold even if the model is fooled.

**Be ready for:** How do you treat a single success? What about multilingual attacks? How often do you repeat it?

## 9. Which signals do you monitor in production to notice quality problems?

**Short answer (what must be in the first 30 seconds):** Sampled quality scores, refusal and "no answer" rates, format errors, retries and rephrasing, escalations, edits, latency and cost, split by version and segment.

**Detailed answer:** No single signal is sufficient. Implicit behaviour is frequent but ambiguous, human review is accurate but rare, and judges lie in between. I define quality objectives with an error budget and alerts with example traces. Every confirmed failure becomes a regression case.

**Be ready for:** How do you detect a silent provider change? How do you protect privacy? What is a useful alert threshold?

## 10. How large must an evaluation set be?

**Short answer (what must be in the first 30 seconds):** Large enough to detect the smallest difference you would act on, per important slice.

**Detailed answer:** For a pass rate near 85%, 100 cases give about ±7 points, 400 about ±3.5 and 1,600 about ±1.75. Paired comparisons need fewer, because only disagreements matter. For rare critical failures, size does not help enough, so I collect such cases deliberately. I start with about 50 to 100 for direction and grow the set where decisions need precision.

**Be ready for:** What if labels are expensive? How do repeated runs change the calculation? How do you show uncertainty to non-experts?
