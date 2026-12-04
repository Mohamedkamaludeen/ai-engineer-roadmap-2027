# Validation answers — Module 14: Production AI Engineering and MLOps

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Serving models

### Inference services

1. *Explain:* Why should readiness be separate from liveness for a model service?

   **Expected:** The process lives while the model is still loading. Readiness keeps traffic away until a test inference succeeds, while liveness restarts only a stuck process.

2. *Do:* Build a service whose readiness endpoint returns 503 until warm-up has finished.

   **Expected:** During start-up `/ready` gives 503 and `/live` 200. After a successful test prediction both give 200.

### Queues and background work

1. *Explain:* When is a queue better than a synchronous call for inference?

   **Expected:** When work takes longer than a client should wait, load is bursty, or expensive capacity must be used evenly. The caller receives a job id and gets the result later.

2. *Do:* Implement a worker that drops jobs whose deadline has passed and reports it.

   **Expected:** Expired jobs have the status "expired" and use no model time.

## 2. Versioning and experiment management

### Experiment tracking and registry

1. *Explain:* What does a model registry give you that a storage bucket does not?

   **Expected:** Versions with metadata, lineage, approval state and stable aliases such as "production", so that services and pipelines refer to a role and the history is auditable.

2. *Do:* Log three runs with MLflow, register the best and load it by alias.

   **Expected:** The service code contains no version number, and changing the alias changes the served model after reload.

## 3. Pipelines and automation

### ML pipelines

1. *Explain:* When is Kubeflow a poor choice?

   **Expected:** For a small team with few models. Its operation costs more than a scheduled container job with tracking. It pays off with many pipelines, Kubernetes skills and platform ownership.

2. *Do:* Split a training script into validate, train, evaluate and register steps that stop when a gate fails.

   **Expected:** Bad data stops before training, and a weak model is not registered.

### CI/CD for models

1. *Explain:* Why should model weights often be kept outside the container image?

   **Expected:** Images become huge and slow to pull, and every model change needs a new build. Weights can be downloaded or mounted by version and cached on nodes. Baking them in is simpler for small models and gives one immutable artefact.

2. *Do:* Write a workflow that runs tests, a small evaluation and an image build, and deploys only on success.

   **Expected:** A commit that lowers the score below the threshold stops before deployment.

## 4. Release strategies

### Safe releases

1. *Explain:* What question does a canary answer, and what question does an A/B test answer?

   **Expected:** A canary asks "is the new version safe to run?" with a small share and fast metrics. An A/B test asks "is it better for users or business?" with enough data for a statistical answer.

2. *Do:* Write a rule for automatic canary termination.

   **Expected:** For example: stop if the error rate exceeds the baseline by 1 point or p95 by 20% over 10 minutes with at least 500 requests.

## 5. Monitoring and drift

### Model monitoring

1. *Explain:* Distinguish data drift and concept drift with an example.

   **Expected:** Data drift: more customers from a new country (inputs change). Concept drift: the same behaviour now means something else, for example fraudsters changed methods (the relation between inputs and label changes).

2. *Do:* Compute a PSI for a feature with bins 50/30/20 before and 30/30/40 now.

   **Expected:** (0.3−0.5)·ln(0.3/0.5) + 0 + (0.4−0.2)·ln(0.4/0.2) = 0.102 + 0.139 ≈ 0.241, a noticeable shift by common rules of thumb.

### Retraining

1. *Explain:* Why can automatic retraining on production data be dangerous?

   **Expected:** Labels may be influenced by the model's own decisions, data may be broken or manipulated, and the errors are then learned. Validation gates and comparison with the champion are essential.

2. *Do:* Write a retraining policy for a demand model.

   **Expected:** It includes trigger, data window, checks, champion comparison, approval, rollback and owner.

## 6. GPU and scale

### GPU serving and autoscaling

1. *Explain:* Why is CPU utilisation a poor autoscaling signal for an LLM server?

   **Expected:** The work happens on the GPU, and even GPU utilisation is near 100% at moderate load. Waiting requests, running sequences and cache use show the real pressure.

2. *Do:* Calculate replicas for 12 requests per second, 6 seconds average duration and 16 concurrent sequences per replica at 70% target use.

   **Expected:** Concurrency 72; capacity 11.2 per replica; 7 replicas, plus one for failure.

### Latency and throughput optimization

1. *Explain:* State Little's law and use it for an inference service.

   **Expected:** Concurrency = arrival rate × average time in the system. At 20 requests per second and 3 seconds each, 60 requests are in progress on average, so capacity must support that plus reserve.

2. *Do:* Load-test at 50%, 100% and 150% of the expected load and find the point where p95 rises sharply.

   **Expected:** The report names the knee of the curve and sets the target load below it.

## 7. Reliability and observability

### Observability

1. *Explain:* Which four fields must each prediction log contain?

   **Expected:** Trace or request id, model and release version, input reference or hash with time, and output with latency. Without them, incidents and later labels cannot be connected.

2. *Do:* Build a dashboard with traffic, p50/p95/p99, errors, cost per hour and one quality signal per version.

   **Expected:** During a canary you can see both versions side by side.

### Resilience

1. *Explain:* What is load shedding, and why is it better than queueing everything?

   **Expected:** Rejecting or degrading some requests early when capacity is exceeded. Unlimited queues make all requests slow until they time out, so capacity is spent on answers nobody waits for.

2. *Do:* Switch off the model in a test environment and document what the user sees.

   **Expected:** The product shows a defined fallback within the deadline, and an alert with a runbook link is triggered.
