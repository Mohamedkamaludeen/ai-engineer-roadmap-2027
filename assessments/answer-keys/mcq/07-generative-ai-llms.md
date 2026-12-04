# Answer key — Module 07: Generative AI and LLM Fundamentals

## Question 1: A

*Which training stage mainly teaches a model to follow requests instead of merely continuing text?*

Preference training then refines which of several possible answers people prefer.

- **A** is correct. The model learns from pairs of instructions and good responses.
- **B** is wrong. It compresses a trained model.
- **C** is wrong. It teaches language and knowledge by predicting the next token.
- **D** is wrong. It converts text to ids and teaches no behaviour.

## Question 2: A

*Why are output tokens usually slower and more expensive than input tokens?*

Limiting output length is often the strongest latency lever.

- **A** is correct. Each output token needs its own forward pass.
- **B** is wrong. No weights change in inference.
- **C** is wrong. All are processed in prefill.
- **D** is wrong. Moderation may exist but is not the reason for the sequential cost.

## Question 3: B

*What does a reasoning model's hidden thinking usually mean for your application?*

Use reasoning where the task needs multiple steps, control its budget and test whether it actually helps.

- **A** is wrong. It improves many tasks and guarantees none.
- **B** is correct. The model spends tokens before the visible answer.
- **C** is wrong. Providers normally bill these tokens.
- **D** is wrong. Visible reasoning may not reflect the true cause.

## Question 4: C

*What does raising the temperature do?*

It changes variety, not knowledge. For factual or structured tasks keep it low.

- **A** is wrong. Speed is unchanged.
- **B** is wrong. Randomness adds variety, not knowledge.
- **C** is correct. Logits are divided by the temperature before softmax.
- **D** is wrong. The window is an architectural limit.

## Question 5: B

*Token probabilities are 0.6, 0.25, 0.1 and 0.05. Which tokens can be sampled with top_p = 0.9?*

Nucleus sampling adapts to the shape: few candidates when the model is sure and many when it is not.

- **A** is wrong. Its probability of 0.6 does not reach 0.9.
- **B** is correct. 0.6 + 0.25 = 0.85 is below 0.9, so the third is added to reach 0.95.
- **C** is wrong. They sum to 0.85, which is less than 0.9.
- **D** is wrong. The smallest sufficient set has three tokens.

## Question 6: B

*A team sets temperature to 0 and writes tests that compare the complete output text. The tests fail occasionally. Why?*

Assert on properties: schema, required facts, forbidden content and rubric scores. Use exact equality only for values that your own code computes.

- **A** is wrong. It chooses the most likely token.
- **B** is correct. Small numerical differences can change one token and everything after it.
- **C** is wrong. It is not.
- **D** is wrong. It is fixed for a model version.

## Question 7: B

*A chat application fails with context-length errors after long conversations. Which approach is best?*

Store the full history in a database and construct a context for each request. They are different things.

- **A** is wrong. It postpones the problem and raises cost with every turn.
- **B** is correct. It bounds tokens and keeps important facts.
- **C** is wrong. It breaks references and tool-call pairs.
- **D** is wrong. This removes rules and identity.

## Question 8: C

*You switch to a better embedding model but keep the stored vectors. What happens?*

Version the embedding model with the index and plan a re-embedding job with a switch-over.

- **A** is wrong. No such conversion exists.
- **B** is wrong. Queries and documents must share one space; stored vectors never adapt.
- **C** is correct. The two models define unrelated vector spaces.
- **D** is wrong. All are affected.

## Question 9: B

*Semantic search for error code "E-4412" returns articles about other codes. Why?*

This is a main reason for hybrid search in Module 09.

- **A** is wrong. A higher threshold would return nothing useful, since the vectors cannot separate the codes.
- **B** is correct. An exact keyword index handles these queries.
- **C** is wrong. It is the usual measure.
- **D** is wrong. Fewer dimensions would not help.

## Question 10: B

*What is the best description of a hallucination?*

Distinguish contradicting the given source from adding unsupported claims, because the mitigations differ.

- **A** is wrong. Length is not the issue.
- **B** is correct. The form is convincing and the content is wrong.
- **C** is wrong. This is an infrastructure fault.
- **D** is wrong. A refusal may be right or wrong, but it states nothing false.

## Question 11: B, C

*Which measures reduce the harm of hallucinations in a support assistant? (Select all that apply)*

No single measure removes the problem. Combine grounding, abstention, verification and a path to a human.

- **A** is wrong. A longer answer offers more room for unsupported claims.
- **B** is correct. It ties claims to evidence that can be checked.
- **C** is correct. Without this option the model is pushed to guess.
- **D** is wrong. Tone does not improve truth.

## Question 12: D

*A user writes "I think the limit is 50 MB, right?" and the model agrees, although the document says 20 MB. Which weakness is this?*

Add evaluation cases in which the user is confidently wrong, and instruct the model to correct with reference to the source.

- **A** is wrong. The number was read correctly.
- **B** is wrong. The exchange is short, and the document was provided.
- **C** is wrong. It does not explain agreement with the user.
- **D** is correct. Preference training can reward agreeable answers.

## Question 13: C

*Which question should come first when choosing a model?*

Write requirements, build a small evaluation set, then compare two or three candidates.

- **A** is wrong. This matters only if the task needs it.
- **B** is wrong. Popularity says nothing about your task.
- **C** is correct. Requirements make the comparison meaningful.
- **D** is wrong. Size does not guarantee suitability.

## Question 14: D

*Roughly how much memory do the weights of a 70-billion-parameter model need at 4 bits per parameter?*

Add the KV cache, runtime overhead and some headroom before choosing the hardware.

- **A** is wrong. This is the 8-bit size.
- **B** is wrong. This is the 16-bit size.
- **C** is wrong. This would need 2 bits per parameter.
- **D** is correct. 70 billion × 0.5 bytes.

## Question 15: D

*When does self-hosting an open model usually make financial sense?*

Privacy, latency control or customisation can justify it even without savings. Calculate utilisation honestly.

- **A** is wrong. Hardware and people are the main costs.
- **B** is wrong. Small models are often the best candidates.
- **C** is wrong. An API is far cheaper at low volume.
- **D** is correct. Idle GPUs cost as much as busy ones.

## Question 16: A

*Average latency is 1.2 s and p95 is 9 s. Which investigation is the most promising?*

Trace each phase separately: queue, prefill, decode, tools and retries.

- **A** is correct. The tail usually has a distinct cause.
- **B** is wrong. It does not influence latency.
- **C** is wrong. One user in twenty waits 9 seconds.
- **D** is wrong. The time is spent in the model call.

## Question 17: A

*Model A costs 0.002 per call with 60% task success, and model B costs 0.003 with 95%. Failures are retried once, and after that a person handles the task for 1.00. Which is cheaper per task?*

Include the cost of failure. For most business tasks it is larger than the price of tokens.

- **A** is correct. A: 0.002 × 1.4 + 0.16 × 1.00 ≈ 0.163. B: 0.003 × 1.05 + 0.0025 ≈ 0.0057.
- **B** is wrong. The results differ by more than a factor of twenty.
- **C** is wrong. All necessary values are given.
- **D** is wrong. The cost of human handling dominates.

## Question 18: B

*What does "open weights" guarantee?*

Let someone responsible read the licence before a model reaches production.

- **A** is wrong. Openness does not ensure this.
- **B** is correct. The licence may still limit use.
- **C** is wrong. Some licences restrict it.
- **D** is wrong. It frequently is not.
