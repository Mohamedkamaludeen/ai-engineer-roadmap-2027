# Answer key — Module 13: AI Evaluation and Quality Engineering

## Question 1: C

*Which part of an LLM application should still be tested with exact equality?*

Move as much as possible into deterministic code, then evaluate the remaining model behaviour with rates.

- **A** is wrong. It needs a rubric.
- **B** is wrong. Even then several texts can be correct, and small changes occur.
- **C** is correct. It is deterministic code.
- **D** is wrong. It has no exact expected value.

## Question 2: B

*What is the best first step when building an evaluation for an existing assistant?*

Metrics should be derived from failures that matter to users.

- **A** is wrong. It is an uncalibrated judge.
- **B** is correct. It shows which metrics matter.
- **C** is wrong. It does not represent your task.
- **D** is wrong. You get numbers without knowing what they mean.

## Question 3: B

*What is a golden dataset?*

Maintain it like code, with review, history and an owner.

- **A** is wrong. It shows strengths and not expected behaviour.
- **B** is correct. It is the reference for comparisons.
- **C** is wrong. Raw logs have no trusted labels.
- **D** is wrong. This would be contamination.

## Question 4: D

*Two annotators agree on 90% of labels, but 88% of all cases are "good". What does kappa tell you that raw agreement does not?*

Low kappa usually means an unclear guideline, so fix it before labelling more.

- **A** is wrong. This is a different calculation.
- **B** is wrong. It concerns the annotators only.
- **C** is wrong. It is symmetric and needs no truth.
- **D** is correct. With such skewed labels, high raw agreement can be mostly chance.

## Question 5: C

*Your evaluation set consists of 200 cases from launch month. A year later scores are stable, but complaints rise. What is the most likely reason?*

Add sampled production cases regularly and keep the old ones as a regression set with its own score.

- **A** is wrong. The number is not the problem.
- **B** is wrong. It is worth checking, but then the old cases would rise, not stay stable.
- **C** is correct. New topics, languages or products are missing.
- **D** is wrong. A fixed model does not forget.

## Question 6: C

*An extraction feature returns "€1,200.00" and the expected value is 1200. Which metric is appropriate?*

Normalise only what is irrelevant to the product. If the format matters, test it separately.

- **A** is wrong. It says nothing about the value.
- **B** is wrong. It is designed for translation texts.
- **C** is correct. It measures the value and not the notation.
- **D** is wrong. It marks a correct value as wrong; test the format separately if it matters.

## Question 7: A

*Context recall is low, and faithfulness is high. What should you improve?*

Read metrics in combinations. Each combination points to a stage.

- **A** is correct. The answer uses what it gets correctly.
- **B** is wrong. It does not change the context.
- **C** is wrong. It does not bring missing evidence.
- **D** is wrong. High faithfulness shows that it is followed.

## Question 8: A

*What does faithfulness measure in a RAG system?*

Correctness needs a reference answer; faithfulness needs only the context.

- **A** is correct. It compares the answer with the context.
- **B** is wrong. This needs other signals.
- **C** is wrong. The context itself may be wrong.
- **D** is wrong. It is latency.

## Question 9: D

*An answer "I could not find this in the documents" is given for an answerable question. Which metric reveals this problem while faithfulness is perfect?*

Report both sides: wrong abstention and missing abstention.

- **A** is wrong. It is unrelated.
- **B** is wrong. A short answer may be right or wrong.
- **C** is wrong. It looks at the retrieved passages and not at the refusal.
- **D** is correct. The answer makes no unsupported claim, yet it fails the user.

## Question 10: B

*What is position bias in an LLM judge?*

Evaluate both orders and accept only consistent verdicts.

- **A** is wrong. The term has nothing to do with places.
- **B** is correct. The first or second answer is favoured.
- **C** is wrong. It is a model.
- **D** is wrong. That would be a style preference, not the effect of order.

## Question 11: D

*A judge agrees with people in 92% of cases. 90% of the outputs are good. The judge finds only 30% of the bad outputs. What follows?*

Report the rate separately for good and bad outputs, as you would for any classifier.

- **A** is wrong. 92% hides the weakness on the few bad cases.
- **B** is wrong. The human labels are the reference.
- **C** is wrong. There were few.
- **D** is correct. Overall agreement is dominated by good cases.

## Question 12: D

*Model X is judged by model X and wins against model Y. Before trusting the result you should:*

Judge identity, order, length and style are confounders that you control like in any experiment.

- **A** is wrong. This falsifies the comparison.
- **B** is wrong. More cases reduce noise and not bias.
- **C** is wrong. This is the risk.
- **D** is correct. Judges can favour text similar to their own.

## Question 13: A

*Why should release thresholds be defined before the evaluation run?*

Write down exceptions and who may approve them.

- **A** is correct. Afterwards, every result can be justified.
- **B** is wrong. Speed is unaffected.
- **C** is wrong. It does not depend on them.
- **D** is wrong. It is a question of method.

## Question 14: A

*A test case passes in 7 of 10 runs. What should the CI do with it?*

In AI testing, "flaky" often means that the feature itself is unreliable.

- **A** is correct. The instability is information about the product.
- **B** is wrong. You would hide a 30% failure rate.
- **C** is wrong. It guarantees a green result and means nothing.
- **D** is wrong. Users experience the failures.

## Question 15: C

*A new prompt improves the average from 81% to 84% on 300 cases. In the slice "refund disputes" (n = 25) it falls from 92% to 72%. What do you do?*

Collect more cases for the slice, read the failures and decide by risk.

- **A** is wrong. The evidence is weak, but the cost of an error is high.
- **B** is wrong. Averages hide harm for a group.
- **C** is correct. 5 more failures of 25 in a sensitive area deserve a closer look.
- **D** is wrong. It removes the warning.

## Question 16: C

*Why is a high score on a well-known public benchmark weak evidence for your product?*

Use public results for a shortlist and your own set for the decision.

- **A** is wrong. They are useful for orientation.
- **B** is wrong. They can, with care.
- **C** is correct. Relevance and contamination are both in question.
- **D** is wrong. Most measure task performance.

## Question 17: D

*What is the purpose of sampling production traffic for evaluation?*

Follow privacy rules, choose samples deliberately, and turn failures into test cases.

- **A** is wrong. Sampling does not create traffic.
- **B** is wrong. Both are needed.
- **C** is wrong. This would be risky.
- **D** is correct. Offline sets age and are incomplete.

## Question 18: B

*A feedback button shows 96% thumbs up from 1.5% of users. What can you conclude?*

Combine it with behaviour such as repeated questions, edits, escalations and reviewed samples.

- **A** is wrong. Approval is not correctness, and the sample is not random.
- **B** is correct. Silent users may have failed or left.
- **C** is wrong. It is the weakest reason to stop.
- **D** is wrong. Their opinion is unknown.

## Question 19: C

*Nightly evaluation costs 400 per run because a large judge scores 5,000 outputs. Which change reduces the cost with the least loss of information?*

Design the evaluation as a funnel: cheap and exact checks first, people last.

- **A** is wrong. It misses new failures.
- **B** is wrong. Without calibration the judgement may become useless.
- **C** is correct. Only uncertain or changed cases need the expensive judge.
- **D** is wrong. You lose all information.
