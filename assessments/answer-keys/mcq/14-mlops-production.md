# Answer key — Module 14: Production AI Engineering and MLOps

## Question 1: D

*A model takes 90 seconds to load. Kubernetes sends traffic immediately and requests fail. What is missing?*

Use a startup probe or generous liveness settings so that slow loading does not cause restart loops.

- **A** is wrong. It is not involved.
- **B** is wrong. It would restart the pod while it is loading.
- **C** is wrong. It makes starting slower.
- **D** is correct. Traffic is then sent only to usable pods.

## Question 2: A

*Which serving mode fits "score all 8 million customers every night"?*

Batch jobs can use cheaper, interruptible capacity and large batches.

- **A** is correct. Nobody waits for a single result and throughput matters.
- **B** is wrong. It is meant for interactive text.
- **C** is wrong. It does not fit the purpose.
- **D** is wrong. It wastes overhead and fails easily.

## Question 3: A

*A queue worker crashes after generating a report but before acknowledging the message. What happens, and what protects you?*

Store results under a job id and check before starting expensive work.

- **A** is correct. At-least-once delivery is normal.
- **B** is wrong. Exactly-once processing needs your design.
- **C** is wrong. Unacknowledged messages return.
- **D** is wrong. It affects only this one.

## Question 4: D

*What is the main purpose of experiment tracking?*

A run without a data version and code commit is an anecdote.

- **A** is wrong. It adds minimal overhead.
- **B** is wrong. It is the task of the serving layer.
- **C** is wrong. It records results and does not evaluate by itself.
- **D** is correct. Memory and file names are not enough.

## Question 5: D

*Predictions from March cannot be reproduced, although the model version is known. What was most likely not versioned?*

Package preprocessing with the model, or version them together as one release.

- **A** is wrong. It matters for repeating the training, not for repeating a prediction with the same model.
- **B** is wrong. It is only a label.
- **C** is wrong. It has no influence.
- **D** is correct. The model alone does not define the prediction.

## Question 6: C

*A pipeline trains and deploys automatically each night. Upstream, a column was filled with zeros. What should have stopped the release?*

Automation without gates automates mistakes.

- **A** is wrong. It learns the wrong data too.
- **B** is wrong. The broken model answers as fast as the good one.
- **C** is correct. Both detect the problem before users do.
- **D** is wrong. It would deploy the bad model sooner.

## Question 7: B

*When is a scheduled container with experiment tracking preferable to Kubeflow?*

Choose the smallest automation that gives repeatability, gates and traceability.

- **A** is wrong. Then neither helps.
- **B** is correct. The simple solution meets the need with little operation.
- **C** is wrong. A platform becomes worthwhile.
- **D** is wrong. Any container can train.

## Question 8: D

*What is a shadow deployment?*

Make sure that shadow traffic causes no side effects, such as emails or payments.

- **A** is wrong. Logging is essential for the comparison.
- **B** is wrong. That is a canary with real user impact.
- **C** is wrong. It is disaster recovery.
- **D** is correct. It tests behaviour without user risk.

## Question 9: D

*A canary with 1% of traffic shows equal error rates after 40 requests. Can you go to 100%?*

At 1% errors, 40 requests contain 0.4 errors on average. You cannot see a doubling.

- **A** is wrong. They may, in steps.
- **B** is wrong. Random variation hides problems at 40 requests.
- **C** is wrong. The weekday does not add evidence.
- **D** is correct. Define a minimum number of requests and time.

## Question 10: D

*After a rollback of the model, predictions are worse than before the release. The release also changed the embedding index. What was overlooked?*

Define a release as the set of everything that must match: model, features, prompt, index, schema.

- **A** is wrong. A complete rollback restores the old state.
- **B** is wrong. It worked before the release, so time is not the explanation.
- **C** is wrong. It does not explain the state after rollback.
- **D** is correct. The old model now works with incompatible data.

## Question 11: B

*An A/B test assigns users randomly on every request. What is the problem?*

Assign with a hash of user id and experiment name.

- **A** is wrong. They are not.
- **B** is correct. Assignment must be sticky per user or unit.
- **C** is wrong. Randomisation is necessary; the unit is wrong.
- **D** is wrong. Two are sufficient.

## Question 12: B

*Customers from a new country start to use the product, and the input distribution changes. What is this?*

Data drift is a warning and not a proof of worse quality. Check performance by segment.

- **A** is wrong. Here the relationship between input and target changes.
- **B** is correct. The inputs change while the relationship may stay the same.
- **C** is wrong. It is a training problem.
- **D** is wrong. It is a software fault.

## Question 13: A, D

*Fraud labels arrive after 60 days. How can you notice model problems earlier? (Select all that apply)*

Combine fast proxies with slow truth, and calibrate the proxies when labels arrive.

- **A** is correct. It gives early labels without selection bias.
- **B** is wrong. It is correct but too late on its own.
- **C** is wrong. The model would always agree with itself.
- **D** is correct. Changes appear immediately, without labels.

## Question 14: A

*A credit model only receives outcomes for approved applicants and is retrained automatically on them. What is the long-term risk?*

Keep a small randomised approval group where legally and ethically possible, or use methods for selection bias.

- **A** is correct. The training data is selected by the model.
- **B** is wrong. It is real and selectively collected.
- **C** is wrong. The main problem is selective data; the direction of the change is not certain.
- **D** is wrong. Timing does not change.

## Question 15: D

*An LLM service gets 10 requests per second, each taking 5 seconds. How many requests are in progress on average?*

Compare this with the concurrent sequences a replica supports, and plan reserve for peaks and failures.

- **A** is wrong. It adds the numbers.
- **B** is wrong. It divides instead of multiplying.
- **C** is wrong. This is the arrival rate.
- **D** is correct. Little's law: 10 × 5.

## Question 16: A

*Which signal is best for autoscaling an LLM inference server?*

Consider start-up time: if a replica needs five minutes, scale before the queue becomes long.

- **A** is correct. It reflects the actual queue and capacity use.
- **B** is wrong. It is constant.
- **C** is wrong. It is close to 100% at moderate load and cannot show a growing queue.
- **D** is wrong. It depends on the log configuration.

## Question 17: A

*Throughput of a GPU service increases with larger batches, and users complain. Why?*

Set a maximum waiting time for batches and separate interactive and offline traffic.

- **A** is correct. Batching trades latency for throughput.
- **B** is wrong. It is most efficient with larger batches.
- **C** is wrong. They can move in opposite directions.
- **D** is wrong. The results remain essentially the same.

## Question 18: B

*Which log entry helps most when a customer disputes a decision from last month?*

Define retention and access, because such logs may contain personal data.

- **A** is wrong. It contains no evidence.
- **B** is correct. It lets you reconstruct the decision.
- **C** is wrong. It does not describe this decision.
- **D** is wrong. It belongs in versioned storage and not in a log line.

## Question 19: A

*At 150% load, a service accepts everything. All requests time out after 30 seconds, although the GPU is busy the whole time. Which change helps most?*

This is called goodput collapse. Admission control keeps part of the users fully served.

- **A** is correct. Capacity is used for answers that are still needed.
- **B** is wrong. They increase the load.
- **C** is wrong. It saves almost nothing.
- **D** is wrong. The queue grows further.
