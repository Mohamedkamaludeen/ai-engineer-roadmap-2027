# Answer key — Module 12: Fine-Tuning and Model Adaptation

## Question 1: A

*Which need is the best reason for fine-tuning?*

Think "how to answer" for fine-tuning and "what to answer from" for retrieval.

- **A** is correct. Behaviour and format are what fine-tuning teaches well.
- **B** is wrong. Use a tool or retrieval for changing facts.
- **C** is wrong. This is an authorised tool call.
- **D** is wrong. Retrieval provides verifiable sources.

## Question 2: C

*Which step must come before fine-tuning?*

In many projects the better prompt already solves the problem, and the dataset becomes an evaluation set.

- **A** is wrong. You need it for the decision.
- **B** is wrong. Data without a baseline and criteria cannot show whether training helped.
- **C** is correct. Otherwise you cannot show that training helped.
- **D** is wrong. Small experiments need little hardware.

## Question 3: D

*A narrow extraction task runs on a large model with excellent quality and high cost. What is the most promising use of fine-tuning?*

Check provider terms before using model outputs for training and keep the large model as fallback and teacher.

- **A** is wrong. Price per token stays the same, and a shorter prompt can be tested without training.
- **B** is wrong. It does not reduce cost.
- **C** is wrong. It does not teach the task.
- **D** is correct. This is distillation and lowers cost and latency.

## Question 4: A

*In a supervised instruction dataset, what is the target the model learns to produce?*

Print tokens and labels of a few examples before each training run. Most format bugs become visible there.

- **A** is correct. The prompt part is normally masked out of the loss.
- **B** is wrong. It is input.
- **C** is wrong. It is input.
- **D** is wrong. It belongs to embedding training.

## Question 5: A

*After fine-tuning, the model writes a correct answer and then continues endlessly with invented user questions. What was probably wrong?*

Check that the same chat template is used in training and serving, including the final token.

- **A** is correct. The model never learned to stop.
- **B** is wrong. It does not influence the weights.
- **C** is wrong. A low rate would weaken the whole effect, not only the stopping.
- **D** is wrong. A low rank weakens adaptation but does not cause this pattern.

## Question 6: B

*2,000 training examples are paraphrases of 100 original tickets, and the test set was sampled randomly from all of them. What follows?*

Split first, then augment only the training part.

- **A** is wrong. They can, if they remain in one split.
- **B** is correct. The split must be made by original ticket.
- **C** is wrong. It runs, but the measurement is wrong.
- **D** is wrong. A larger rank does not repair a contaminated measurement.

## Question 7: B

*Which dataset is likely to give the better result for a tone-of-voice task?*

Start with a few hundred excellent examples, measure, and add data for the remaining error categories.

- **A** is wrong. They show a different task.
- **B** is correct. Consistency and quality define the behaviour.
- **C** is wrong. The model learns the mixture, including the mistakes.
- **D** is wrong. There is hardly any variety.

## Question 8: C

*What does LoRA keep frozen?*

This explains the small memory need and why several adapters can share a base model.

- **A** is wrong. It is unrelated.
- **B** is wrong. They are the trained part during the whole run.
- **C** is correct. Only the small additional matrices are trained.
- **D** is wrong. It is updated in each step.

## Question 9: B

*How many parameters does a LoRA update with rank 16 add to a linear layer with 4096 inputs and 1024 outputs?*

Compare with the full layer: about 2%. The ratio improves for larger layers.

- **A** is wrong. It counts only the input side.
- **B** is correct. 16 × (4096 + 1024).
- **C** is wrong. This is the number of weights in the full layer.
- **D** is wrong. It squares the rank.

## Question 10: D

*In QLoRA, why can a model be trained whose full-precision weights do not fit on the GPU?*

The price is somewhat slower training and possible small quality differences, which you measure.

- **A** is wrong. The architecture is unchanged.
- **B** is wrong. It is in GPU memory in quantised form.
- **C** is wrong. Base weights have no gradients, and adapter gradients use 16-bit.
- **D** is correct. Both large memory items shrink.

## Question 11: B

*Doubling LoRA's rank from 16 to 32 gives no better validation result. What is the sensible conclusion?*

Change one variable at a time, and prefer the smallest configuration with equal quality.

- **A** is wrong. One flat comparison does not prove this.
- **B** is correct. More parameters did not help.
- **C** is wrong. It costs memory and raises the overfitting risk without evidence.
- **D** is wrong. It is widely used with them.

## Question 12: C

*What is the purpose of a smoke test on 20 examples before the long run?*

Ten minutes here can save a night of GPU time.

- **A** is wrong. It is not used here.
- **B** is wrong. It only excludes broken settings.
- **C** is correct. If it cannot overfit them, there is a bug.
- **D** is wrong. 20 memorised examples say nothing about it.

## Question 13: A

*Validation loss is lowest at step 600, and training continued to step 2,000 with rising validation loss. Which checkpoint should you examine first?*

Confirm with task metrics too, because the lowest loss does not always give the best generations.

- **A** is correct. It generalises best according to the validation set.
- **B** is wrong. It has hardly learned anything.
- **C** is wrong. It is probably overfitted.
- **D** is wrong. It is not a standard first choice here.

## Question 14: C

*A model fine-tuned on short product answers can no longer write longer general text well. What is this called, and what helps?*

If the model is used only for one narrow task, the loss may be acceptable. Decide it consciously.

- **A** is wrong. Drift concerns changing inputs over time, and a higher rate worsens forgetting.
- **B** is wrong. The cause is the training, not the number format.
- **C** is correct. The training shifted behaviour too strongly.
- **D** is wrong. Longer training makes it worse.

## Question 15: D

*Which comparison shows most fairly whether fine-tuning was worthwhile?*

Include cost, latency and maintenance in the table. A quality tie can still be a win for cost.

- **A** is wrong. The baseline is artificially weak.
- **B** is wrong. It always falls and says little about use.
- **C** is wrong. They are not independent.
- **D** is correct. It includes the realistic alternatives.

## Question 16: A

*After tuning on harmless customer service data, the model answers dangerous requests that it used to refuse. What should you conclude?*

Add refusal examples to the data, keep external guardrails and block a release that fails the safety set.

- **A** is correct. The effect is known even with benign data.
- **B** is wrong. It refused before; the training changed the behaviour.
- **C** is wrong. The effect is real.
- **D** is wrong. Possible, but not needed for the effect.

## Question 17: C

*When is it useful to serve LoRA adapters without merging them?*

Test the throughput with the expected number of active adapters.

- **A** is wrong. It does not depend on merging.
- **B** is wrong. An adapter needs its base.
- **C** is correct. Adapters are small and can be selected per request.
- **D** is wrong. Merging is simpler and slightly faster here.

## Question 18: D

*An adapter was trained on revision A of the base model and is loaded on revision B. What is the risk?*

Store the exact base revision in the adapter's metadata, and verify it at start-up.

- **A** is wrong. Only if you implement such a check; shapes usually match.
- **B** is wrong. No training occurs at loading.
- **C** is wrong. This is not a technical effect.
- **D** is correct. Shapes match, so there may be no error.

## Question 19: D

*Which record is most important if someone requests deletion of their data from a fine-tuned model?*

Best prevention: remove personal data before training and document it.

- **A** is wrong. It is irrelevant for the request.
- **B** is wrong. It does not identify the data.
- **C** is wrong. It does not help to find the person's data.
- **D** is correct. Without lineage you cannot even identify the affected models.
