# Multiple choice — Module 14: Production AI Engineering and MLOps

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/14-mlops-production.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Serving models*

A model takes 90 seconds to load. Kubernetes sends traffic immediately and requests fail. What is missing?

- **A.** More CPU requests on the database
- **B.** A liveness probe that restarts the pod as soon as the first requests have failed
- **C.** A larger Docker image
- **D.** A readiness probe that succeeds only after the model is loaded and warmed up

## Question 2

*Intermediate · Serving models*

Which serving mode fits "score all 8 million customers every night"?

- **A.** Batch inference
- **B.** Streaming inference with token output
- **C.** Edge inference on customers' phones
- **D.** A synchronous API call per customer from a browser

## Question 3

*Intermediate · Serving models*

A queue worker crashes after generating a report but before acknowledging the message. What happens, and what protects you?

- **A.** The message is delivered again; an idempotent consumer avoids a duplicate result
- **B.** The report is generated exactly once by definition
- **C.** The message is lost, because the worker had already taken it from the queue before the crash
- **D.** The queue deletes all messages

## Question 4

*Beginner · Versioning and experiment management*

What is the main purpose of experiment tracking?

- **A.** Make training faster
- **B.** Serve the model
- **C.** Replace the test set by comparing the training metrics of many runs automatically
- **D.** Record parameters, data, code version and results so that runs can be compared and repeated

## Question 5

*Advanced · Versioning and experiment management*

Predictions from March cannot be reproduced, although the model version is known. What was most likely not versioned?

- **A.** The random seed that the model used during its training
- **B.** The name of the registry
- **C.** The colour of the dashboard
- **D.** The preprocessing or feature code and the environment

## Question 6

*Intermediate · Pipelines and automation*

A pipeline trains and deploys automatically each night. Upstream, a column was filled with zeros. What should have stopped the release?

- **A.** A larger model
- **B.** An alert on the latency of the prediction service, sent to the engineer on call during the night
- **C.** A data validation step before training and an evaluation gate against the current model
- **D.** A faster orchestrator

## Question 7

*Intermediate · Pipelines and automation*

When is a scheduled container with experiment tracking preferable to Kubeflow?

- **A.** When no data is available
- **B.** With a few models and a small team without a platform group
- **C.** With many pipelines from several teams that share data and infrastructure
- **D.** Never, because only Kubeflow can train models

## Question 8

*Beginner · Release strategies*

What is a shadow deployment?

- **A.** A model without logging
- **B.** A small share of users receives the new model's answers without being told about it
- **C.** A backup in another region
- **D.** The new model receives copies of real requests, but its answers are not shown to users

## Question 9

*Intermediate · Release strategies*

A canary with 1% of traffic shows equal error rates after 40 requests. Can you go to 100%?

- **A.** No, canaries may never go to 100%
- **B.** Yes, because equal error rates show that the new version is not worse
- **C.** Yes, if it is Friday
- **D.** No, the sample is too small to detect relevant differences

## Question 10

*Advanced · Release strategies*

After a rollback of the model, predictions are worse than before the release. The release also changed the embedding index. What was overlooked?

- **A.** Rollbacks always reduce quality
- **B.** The old model was trained on older data and is therefore always worse after some weeks
- **C.** The canary was too short
- **D.** Model and index belong together and must be rolled back as one unit

## Question 11

*Intermediate · Release strategies*

An A/B test assigns users randomly on every request. What is the problem?

- **A.** Requests are always identical
- **B.** Users switch between variants, so effects mix and experience is inconsistent
- **C.** Random assignment is unsuitable for web applications, because requests arrive in irregular intervals
- **D.** The test needs three variants

## Question 12

*Beginner · Monitoring and drift*

Customers from a new country start to use the product, and the input distribution changes. What is this?

- **A.** Concept drift
- **B.** Data drift
- **C.** Overfitting
- **D.** A memory leak

## Question 13

*Advanced · Monitoring and drift*

Fraud labels arrive after 60 days. How can you notice model problems earlier? (Select all that apply)

- **A.** Have a random sample of transactions reviewed by experts quickly
- **B.** Wait 60 days and then check accuracy
- **C.** Use the model's own predictions as labels
- **D.** Monitor input and score distributions by segment

## Question 14

*Advanced · Monitoring and drift*

A credit model only receives outcomes for approved applicants and is retrained automatically on them. What is the long-term risk?

- **A.** A feedback loop: it never learns about rejected cases and confirms its own decisions
- **B.** No risk, since real data is used
- **C.** The model becomes more and more generous, because approved applicants are usually good customers
- **D.** Labels become available sooner

## Question 15

*Intermediate · GPU and scale*

An LLM service gets 10 requests per second, each taking 5 seconds. How many requests are in progress on average?

- **A.** 15
- **B.** 2
- **C.** 10
- **D.** 50

## Question 16

*Advanced · GPU and scale*

Which signal is best for autoscaling an LLM inference server?

- **A.** Number of waiting requests together with running sequences
- **B.** Size of the container image
- **C.** GPU utilisation, because it shows how busy the accelerator is at the moment
- **D.** Number of log lines

## Question 17

*Intermediate · GPU and scale*

Throughput of a GPU service increases with larger batches, and users complain. Why?

- **A.** Requests wait for the batch and compete within it, so individual latency rises
- **B.** The GPU works only with batch size 1
- **C.** Throughput and latency are the same metric
- **D.** Larger batches reduce the precision of the calculation, so that answers become worse and must be repeated

## Question 18

*Beginner · Reliability and observability*

Which log entry helps most when a customer disputes a decision from last month?

- **A.** "Prediction OK"
- **B.** Request id, time, model version, input reference, output and release id
- **C.** The average accuracy of the model in the month of the decision, by region
- **D.** The complete training dataset

## Question 19

*Advanced · Reliability and observability*

At 150% load, a service accepts everything. All requests time out after 30 seconds, although the GPU is busy the whole time. Which change helps most?

- **A.** Reject or degrade excess requests early and drop work whose deadline has passed
- **B.** Add retries in the client
- **C.** Switch off metrics
- **D.** Increase the timeout to several minutes, so that every request receives an answer in the end
