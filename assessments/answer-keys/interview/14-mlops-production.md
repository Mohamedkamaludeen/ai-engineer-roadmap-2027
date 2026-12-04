# Interview answers — Module 14: Production AI Engineering and MLOps

## 1. How do you take a model from a notebook to production?

**Short answer (what must be in the first 30 seconds):** Extract tested code, version data and model, package preprocessing with the model, build an API or batch job, add evaluation gates, release gradually and monitor.

**Detailed answer:** First I define the contract: inputs, outputs, latency, failure behaviour and owner. The notebook becomes modules with tests, and training runs as a pipeline. The model is registered with lineage. The service validates inputs, reports readiness after warm-up and logs versions. The first release runs in shadow mode, then as a canary.

**Be ready for:** What do you test? Which part usually takes longest? When is batch enough?

## 2. Compare shadow, canary, blue-green and A/B testing.

**Short answer (what must be in the first 30 seconds):** Shadow tests without users, canary limits risk to a few, blue-green switches all at once with fast rollback, A/B measures business effect.

**Detailed answer:** They can follow each other: shadow for technical and distribution checks, canary for safety, A/B for value. Blue-green suits changes that need a complete environment, such as a new index. Every step needs criteria for continuing and stopping, a minimum sample and an owner.

**Be ready for:** How do you handle side effects in shadow mode? What is a sticky assignment? What do you do with sessions during a switch?

## 3. Explain the kinds of drift and how you respond.

**Short answer (what must be in the first 30 seconds):** Data drift changes inputs, concept drift changes the relationship to the target, and prediction drift shows in outputs. Investigate the cause before retraining.

**Detailed answer:** Many alerts come from broken pipelines, not from a changed world, so I check data quality first. Then I look at segments and at performance as soon as labels arrive. The response may be fixing a source, adjusting a threshold, adding features, retraining or falling back to rules. For LLM systems, I also watch new topics, provider updates and an ageing document corpus.

**Be ready for:** Which tests do you use? How do you avoid alert fatigue? When is drift harmless?

## 4. How do you scale LLM inference on Kubernetes?

**Short answer (what must be in the first 30 seconds):** Measure concurrency per replica, scale on queue length and running sequences, plan for slow starts, and protect with admission control.

**Detailed answer:** Use GPU node pools with taints, weights cached on nodes or fast volumes, and startup probes. Continuous batching in the server gives the main efficiency gain. Keep a minimum number of replicas for availability, scale ahead for known peaks, and separate interactive from batch traffic. Requests above capacity get a fast, clear answer or a smaller model.

**Be ready for:** How do you reduce cold starts? What about spot GPUs? How do you calculate the replicas?

## 5. What do you version in an AI system?

**Short answer (what must be in the first 30 seconds):** Code, data, features, model, prompt, parameters, tools, index, evaluation set, configuration and environment, tied together by a release id.

**Detailed answer:** Only the combination explains behaviour. A release manifest lists the immutable ids of all parts, and each response carries the release id. The registry holds approval and lineage. This makes rollback, audit and comparison possible. I avoid mutable references such as "latest".

**Be ready for:** How do you version data of several terabytes? What about external models? How do you roll back an index?

## 6. How do you reduce cost for a GPU-based service without losing reliability?

**Short answer (what must be in the first 30 seconds):** Measure utilisation and cost per useful result, improve batching, choose the right model and card, separate workloads, use interruptible capacity for offline work, and cache.

**Detailed answer:** Often the replicas are idle because traffic is uneven or because capacity was planned for peak. I look at quantisation or a smaller model validated by evaluation, prefix caching for repeated prompts, scheduled scaling, and moving batch work into quiet hours on the same GPUs. An API may be cheaper under a certain load, so I calculate the break-even regularly.

**Be ready for:** Which metric do you show finance? What are the risks of spot instances? When is scale to zero right?

## 7. Design the reliability concept for a service that depends on an external model API.

**Short answer (what must be in the first 30 seconds):** Deadlines, limited retries with jitter, circuit breaker, evaluated fallback, admission control, caching, and a defined degraded mode.

**Detailed answer:** I decide per feature what is acceptable: a smaller model, a cached or rule-based answer, an asynchronous job, or an honest message. Limits per tenant stop one customer from using the whole quota. Failure is practised through regular tests in which the provider is blocked. The service objective includes the quality of degraded answers.

**Be ready for:** What is hedging and when is it harmful? How do you detect partial failure? Who decides on switching?

## 8. What belongs in CI/CD for AI compared with normal CI/CD?

**Short answer (what must be in the first 30 seconds):** In addition to code tests: data validation, training or prompt evaluation, comparison with the current version, model artefact checks, and staged release with quality metrics.

**Detailed answer:** The pipeline is triggered by code, data, prompts or a schedule. Expensive steps are cached or run at night, and cheap critical checks on every change. Artefacts are scanned, signed and stored with lineage. Deployment is the beginning of evaluation and not the end, because online metrics decide about promotion.

**Be ready for:** How do you deal with non-determinism? Where do secrets live? Who approves?

## 9. How do you decide when to retrain?

**Short answer (what must be in the first 30 seconds):** When measured or predicted performance loss exceeds the cost and risk of a new version; combine a schedule with drift and performance triggers.

**Detailed answer:** I estimate how fast performance decays by evaluating old models on newer data. That gives a sensible interval. Triggers start a candidate training, not an automatic release. The candidate must beat the champion on recent and on critical data. If the cause is a broken source or a new concept without features, retraining does not help.

**Be ready for:** How do you choose the window? What if labels are biased? When do you automate promotion?

## 10. Describe an incident with an AI system and how you would run it.

**Short answer (what must be in the first 30 seconds):** Detect, limit the damage through rollback or degraded mode, find the cause with traces and versions, communicate, and create tests and structural changes.

**Detailed answer:** Example: answers become wrong after a nightly index update. First the index alias is switched back. Then traces show that a parser change removed tables. Affected answers are identified by release id and the users informed. The result is a gate that compares extraction statistics, a table test set and an alert for falling citation rates. The review asks why the system allowed it and not who did it.

**Be ready for:** How do you set severity if the system is "up"? What do you log for later? How do you tell customers?
