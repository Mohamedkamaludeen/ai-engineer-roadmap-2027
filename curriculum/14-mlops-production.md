# Module 14 — Production AI Engineering and MLOps

Serve models reliably, version everything that changes behaviour, automate pipelines, release safely, watch for drift, and keep latency, throughput and cost under control.

**Stage:** Production AI Engineer · **Milestone:** You can take a model from notebook to a monitored, reversible, cost-controlled production service and run the incident when it fails.

## Learning objectives

- Build inference APIs with async, streaming, batch and queue-based modes
- Track experiments and register models with data, code and environment versions
- Automate training, evaluation and deployment pipelines
- Release models with shadow, canary, blue-green and A/B strategies, and roll back quickly
- Detect data, concept and model drift and decide when to retrain
- Operate GPU workloads with autoscaling, batching and capacity limits
- Observe quality, latency, errors and cost together and design for failure

## Prerequisites

- Modules 04 and 05: models and evaluation
- Modules 08 and 13: LLM application reliability and evaluation gates
- Working knowledge of Docker, Kubernetes and CI/CD

## What changes for a software engineer

**You can reuse:**

- Deployment strategies, observability, SLOs, queues and autoscaling are known; apply them to models
- GitHub Actions and container registries remain the backbone

**You need to extend:**

- A model can be "up" and wrong; health checks do not measure quality
- Rollback may involve model, features, prompts and indexes that must match
- GPUs start slowly, cost much when idle and scale in large steps

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Serving models

*The right serving mode follows from who waits for the result and for how long.*

#### Inference services `Core`

- [ ] Model serving
- [ ] Inference APIs
- [ ] FastAPI for inference
- [ ] Request and response schemas with model version
- [ ] Loading and warm-up
- [ ] Liveness vs readiness
- [ ] Async inference
- [ ] CPU-bound inference and the event loop
- [ ] Streaming inference
- [ ] Batch inference
- [ ] Online vs offline vs near-real-time
- [ ] Graceful shutdown
- [ ] BentoML, KServe and Triton (awareness): the problem they solve
- [ ] ONNX Runtime `Important`

**Validate yourself:**

1. *Explain:* Why should readiness be separate from liveness for a model service?
2. *Do:* Build a service whose readiness endpoint returns 503 until warm-up has finished.

#### Queues and background work `Core`

- [ ] Queue-based inference
- [ ] Background jobs
- [ ] Job status and result storage
- [ ] Idempotent consumers
- [ ] Retries and dead-letter queues
- [ ] Priorities and fairness
- [ ] Backpressure
- [ ] Rate limiting
- [ ] Micro-batching
- [ ] Deadlines and expired work
- [ ] Webhooks and polling

**Validate yourself:**

1. *Explain:* When is a queue better than a synchronous call for inference?
2. *Do:* Implement a worker that drops jobs whose deadline has passed and reports it.

### 2. Versioning and experiment management

*If you cannot name the exact version that gave an answer, you cannot debug or defend it.*

#### Experiment tracking and registry `Core`

- [ ] Experiment tracking
- [ ] Parameters, metrics and artefacts
- [ ] MLflow tracking and registry
- [ ] Model registry
- [ ] Stages, aliases and approvals
- [ ] Model versioning
- [ ] Dataset versioning
- [ ] Environment capture
- [ ] Linking prompts, indexes and models as one release
- [ ] Lineage
- [ ] Reproducing a run
- [ ] Comparing runs honestly

**Validate yourself:**

1. *Explain:* What does a model registry give you that a storage bucket does not?
2. *Do:* Log three runs with MLflow, register the best and load it by alias.

### 3. Pipelines and automation

*Manual steps are where reproducibility dies.*

#### ML pipelines `Core`

- [ ] ML pipelines
- [ ] Steps as containers with typed inputs and outputs
- [ ] Orchestrators
- [ ] Kubeflow Pipelines: what it provides on Kubernetes
- [ ] Lighter alternatives (Airflow, Dagster, managed services)
- [ ] Caching of steps
- [ ] Training pipeline vs inference pipeline
- [ ] Continuous training
- [ ] Data validation gate
- [ ] Evaluation gate
- [ ] Pipeline tests
- [ ] When a script and a scheduler are enough

**Validate yourself:**

1. *Explain:* When is Kubeflow a poor choice?
2. *Do:* Split a training script into validate, train, evaluate and register steps that stop when a gate fails.

#### CI/CD for models `Core`

- [ ] CI for data, code and models
- [ ] GitHub Actions workflows
- [ ] Container images: size, CUDA versions and layers
- [ ] Separating weights from the image
- [ ] Model deployment
- [ ] Infrastructure as code
- [ ] Environment promotion
- [ ] Approval steps
- [ ] Secrets in pipelines
- [ ] Supply-chain checks
- [ ] Release notes for behaviour changes

**Validate yourself:**

1. *Explain:* Why should model weights often be kept outside the container image?
2. *Do:* Write a workflow that runs tests, a small evaluation and an image build, and deploys only on success.

### 4. Release strategies

*Offline results are a prediction. A careful release tests the prediction with limited risk.*

#### Safe releases `Core`

- [ ] Shadow deployment
- [ ] Canary deployment
- [ ] Blue-green deployment
- [ ] A/B testing
- [ ] Difference between canary and A/B test
- [ ] Sticky assignment
- [ ] Guard metrics and automatic stop
- [ ] Rollbacks
- [ ] Compatible rollback of model, features and index
- [ ] Feature flags
- [ ] Champion and challenger
- [ ] Release of prompts

**Validate yourself:**

1. *Explain:* What question does a canary answer, and what question does an A/B test answer?
2. *Do:* Write a rule for automatic canary termination.

### 5. Monitoring and drift

*The world changes after training. Find out before your customers do.*

#### Model monitoring `Core`

- [ ] Model monitoring
- [ ] Data drift
- [ ] Concept drift
- [ ] Model drift
- [ ] Prediction drift
- [ ] Training-serving skew
- [ ] Reference windows
- [ ] Population stability index
- [ ] Statistical tests and sample size
- [ ] Delayed labels
- [ ] Proxy metrics
- [ ] Segment monitoring
- [ ] LLM-specific drift: inputs, provider changes, corpus
- [ ] Alert design
- [ ] From alert to action

**Validate yourself:**

1. *Explain:* Distinguish data drift and concept drift with an example.
2. *Do:* Compute a PSI for a feature with bins 50/30/20 before and 30/30/40 now.

#### Retraining `Important`

- [ ] Retraining triggers: schedule, drift, performance
- [ ] Window selection
- [ ] Feedback loops and selection bias
- [ ] Validation against the current champion
- [ ] Automated promotion vs approval
- [ ] Fallback if retraining fails
- [ ] Cost of retraining
- [ ] When retraining is the wrong answer

**Validate yourself:**

1. *Explain:* Why can automatic retraining on production data be dangerous?
2. *Do:* Write a retraining policy for a demand model.

### 6. GPU and scale

*GPU capacity is the new database connection pool: limited, expensive and easily exhausted.*

#### GPU serving and autoscaling `Important`

- [ ] GPU serving
- [ ] Continuous batching
- [ ] Autoscaling signals: queue length, concurrency, cache use
- [ ] Why CPU use is the wrong signal
- [ ] Cold starts
- [ ] Scale to zero trade-offs
- [ ] GPU sharing and partitioning `Advanced`
- [ ] Node pools, taints and requests
- [ ] Spot instances
- [ ] Multi-model serving
- [ ] Prefill and decode separation `Advanced`
- [ ] Capacity reservation

**Validate yourself:**

1. *Explain:* Why is CPU utilisation a poor autoscaling signal for an LLM server?
2. *Do:* Calculate replicas for 12 requests per second, 6 seconds average duration and 16 concurrent sequences per replica at 70% target use.

#### Latency and throughput optimization `Core`

- [ ] Latency optimization
- [ ] Latency budget per step
- [ ] Throughput optimization
- [ ] Batching trade-off
- [ ] Caching: responses, embeddings, features and prefixes
- [ ] Quantised or smaller models
- [ ] Parallel steps
- [ ] Connection reuse
- [ ] Region placement
- [ ] Little's law
- [ ] Load testing with realistic lengths
- [ ] Tail latency
- [ ] Cost monitoring
- [ ] Cost per request and per tenant
- [ ] Budget alerts and limits

**Validate yourself:**

1. *Explain:* State Little's law and use it for an inference service.
2. *Do:* Load-test at 50%, 100% and 150% of the expected load and find the point where p95 rises sharply.

### 7. Reliability and observability

*Design the failure, then the feature.*

#### Observability `Core`

- [ ] Observability
- [ ] Logging
- [ ] Structured logs with version and trace id
- [ ] Tracing
- [ ] Metrics: rate, errors, duration and saturation
- [ ] Model-specific metrics
- [ ] Quality signals
- [ ] Dashboards for different readers
- [ ] Redaction and retention
- [ ] Service-level objectives with quality
- [ ] Alert fatigue
- [ ] Runbooks

**Validate yourself:**

1. *Explain:* Which four fields must each prediction log contain?
2. *Do:* Build a dashboard with traffic, p50/p95/p99, errors, cost per hour and one quality signal per version.

#### Resilience `Core`

- [ ] Resilience
- [ ] Fault tolerance
- [ ] Timeouts and deadlines
- [ ] Circuit breakers
- [ ] Fallback: smaller model, cache, rules or message
- [ ] Load shedding
- [ ] Bulkheads between tenants
- [ ] Dependency failure tests
- [ ] Multi-region considerations `Important`
- [ ] Disaster recovery for models and indexes
- [ ] Incident response
- [ ] Blameless review with an evaluation case as a result

**Validate yourself:**

1. *Explain:* What is load shedding, and why is it better than queueing everything?
2. *Do:* Switch off the model in a test environment and document what the user sees.

## Practical exercises

- Package a model in a container that starts, reports readiness only after warm-up and shuts down gracefully
- Register two model versions and write an automated promotion rule
- Inject drift into a feature stream and prove that your monitor alerts within one window
- Load-test an inference service, find its limit and write down the autoscaling signal you would use
- Build Project 13 (Production AI API with FastAPI)

## Assessments

- Multiple choice (19 questions): `assessments/mcq/14-mlops-production.md`
- Interview questions (10): `assessments/interview/14-mlops-production.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/14-mlops-production.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/14-mlops-production.md`

## Related projects

- Project 13 — Production AI API with FastAPI: `projects/13-production-ai-api/README.md`

## Completion criteria

- [ ] All 144 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 24 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can take a model from notebook to a monitored, reversible, cost-controlled production service and run the incident when it fails.
