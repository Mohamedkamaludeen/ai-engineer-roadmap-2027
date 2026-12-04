# Validation answers — Module 15: Cloud AI Engineering

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Cloud AI architecture

### Reference architecture

1. *Explain:* Why can the choice of region change an AI architecture?

   **Expected:** Models, GPU types, quotas and search features differ by region, and data may have to stay in a country. You may need another model, another region or cross-region inference with legal review.

2. *Do:* Fill in a table for object storage, managed models, container platform, secrets, queue, relational database and vector search on three clouds.

   **Expected:** For example S3, Blob Storage, Cloud Storage; Bedrock, Azure AI Foundry, Vertex AI; ECS/EKS, Container Apps/AKS, Cloud Run/GKE; and so on.

### Managed model APIs

1. *Explain:* When is provisioned throughput worth it?

   **Expected:** With stable high load, when guaranteed capacity and predictable latency matter and average utilisation is high enough to beat pay-per-token. Calculate the break-even from real traffic.

2. *Do:* Call the same prompt on two clouds' managed model services using identity-based authentication.

   **Expected:** No API key is stored in code or environment files; the role or identity grants access.

## 2. Compute

### Model deployment options

1. *Explain:* When would you choose a managed endpoint over your own Kubernetes deployment?

   **Expected:** When the team wants scaling, patching and rollout features without operating GPUs, and accepts higher unit cost and less control.

2. *Apply:* Choose compute for: a small internal classifier used 50 times a day, an API with constant traffic, a nightly GPU job.

   **Expected:** Serverless function or container with scale to zero; always-on container service; batch job with interruptible GPU capacity.

### Serverless and containers

1. *Explain:* Why can an async container with concurrency 80 be cheaper than functions for an LLM gateway?

   **Expected:** The service mostly waits for the model. One container instance handles many waiting requests, while one function instance per request is paid for during the waiting time.

2. *Do:* Deploy a container service and test streaming, the request timeout and concurrency with 50 parallel calls.

   **Expected:** You know the platform's limits for long responses before users find them.

## 3. Data services

### Storage, databases and search

1. *Explain:* Which questions decide between a managed knowledge base and your own pipeline?

   **Expected:** Control over parsing, chunking and ranking; permission model; supported sources; evaluation access; cost at your scale; and how you would move out.

2. *Do:* Build an event-driven flow: a file arrives in object storage, a queue receives an event, and a worker processes it once.

   **Expected:** Uploading the same file twice does not create duplicate chunks, and failures end in a dead-letter queue.

## 4. Identity, secrets and networking

### Identity and secrets

1. *Explain:* Why use workload identity federation for GitHub Actions?

   **Expected:** The pipeline exchanges a short-lived identity token for cloud credentials, so no long-lived key is stored in the repository and access can be limited to one branch or environment.

2. *Do:* Write a minimal policy that lets a service call exactly one model and read one bucket prefix.

   **Expected:** Calling another model or reading another prefix is denied and visible in the audit log.

### Networking

1. *Explain:* What does a private endpoint change when calling a managed model?

   **Expected:** Traffic stays on the provider's private network and the service can refuse public access. It does not replace authorisation or change the terms for data use.

2. *Do:* Explain with a diagram how a container without internet access reaches object storage, secrets and the model API.

   **Expected:** Each dependency has a private endpoint or gateway, and everything else is blocked.

## 5. Operations

### Monitoring and logging

1. *Explain:* Why do you need an alert on quota usage in addition to errors?

   **Expected:** Rate-limit errors appear when users are already affected. An alert at 70% leaves time to request more quota, shift load or change the model.

2. *Do:* Create an alert for tokens per minute at 70% of the limit and test it with a load script.

   **Expected:** The alert fires before the first 429 response.

### Cost optimization

1. *Explain:* Which AI resources are typically expensive while nobody uses them?

   **Expected:** GPU endpoints, provisioned model throughput, vector search clusters with minimum units, NAT gateways and idle development environments.

2. *Do:* Build a monthly cost estimate for a RAG system with 50,000 questions and 2 million chunks.

   **Expected:** The estimate lists model tokens, embeddings, search, database, containers, storage, transfer and logging with assumptions and a range.

## 6. Security and resilience

### Cloud security for AI

1. *Explain:* What is a cost attack on an LLM endpoint, and how do you limit it?

   **Expected:** Someone sends many or very long requests to create high bills. Use authentication, limits per user and tenant, maximum tokens, budgets with automatic action and anomaly alerts.

2. *Do:* Review an architecture with ten security questions and list the three most serious gaps.

   **Expected:** Each gap has an attack scenario, an effect and a fix.

### Disaster recovery

1. *Explain:* Why is a vector index often treated differently from a database in recovery plans?

   **Expected:** It can be derived again from source documents, but re-embedding millions of chunks may take hours and cost money. Compare rebuild time with the recovery objective before deciding to skip backups.

2. *Do:* Delete a test environment and restore it from code and backups while measuring time.

   **Expected:** The measured time is compared with the objective, and missing manual steps are written into code.

## 7. Delivery

### Infrastructure as Code

1. *Explain:* Why must Terraform state be protected like a secret?

   **Expected:** It can contain resource details and sensitive values in plain text, and whoever changes it can influence the infrastructure. Use encrypted remote storage, locking and restricted access.

2. *Do:* Create two environments from one module with different sizes.

   **Expected:** The difference between the environments is only in variable files.

### CI/CD for AI in the cloud

1. *Explain:* What must a rollback of a cloud RAG application consider besides the container image?

   **Expected:** The prompt and model configuration, index version, database schema and infrastructure changes must match the old image.

2. *Do:* Extend a pipeline so that it creates a temporary environment, runs ten evaluation cases and removes it.

   **Expected:** The result appears in the pull request, and no resources remain afterwards.
