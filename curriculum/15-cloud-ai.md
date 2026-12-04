# Module 15 — Cloud AI Engineering

Deploy AI systems on AWS, Azure or Google Cloud using provider-neutral concepts: managed models, storage, search, identity, private networking, serverless and Kubernetes, infrastructure as code, cost control and recovery.

**Stage:** Production AI Engineer · **Milestone:** You can design one AI system three times, once per cloud, and explain what stays the same, what changes, and what it costs.

## Learning objectives

- Map AI building blocks to equivalent services on AWS, Azure and Google Cloud
- Deploy managed models and custom containers with least-privilege identity and private connectivity
- Choose storage, database and vector search services for an AI workload
- Select between serverless, containers and Kubernetes for each component
- Describe the whole environment in Terraform and deliver it through CI/CD
- Control cost with quotas, budgets, tagging and the right pricing model
- Plan security, monitoring and disaster recovery for models, indexes and prompts

## Prerequisites

- Module 14: serving, release strategies and observability
- Module 09: retrieval components
- Practical experience with at least one cloud; learn the second and third by comparison

## What changes for a software engineer

**You can reuse:**

- Your AWS and Azure experience covers most of this module; concentrate on AI-specific quotas, GPUs, data flows and pricing
- Well-architected reviews apply with additional questions about models and data

**You need to extend:**

- Model quota and region availability can decide the architecture
- Data-processing terms and residency of prompts need explicit review
- GPU capacity is not always available on demand

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Cloud AI architecture

*Learn the roles of components first. Service names are then a lookup table.*

#### Reference architecture `Core`

- [ ] Cloud AI architecture
- [ ] Control plane vs data plane
- [ ] Ingestion, index, model, application and observability parts
- [ ] Mapping services across AWS, Azure and Google Cloud
- [ ] Regions and model availability
- [ ] Accounts, subscriptions and projects per environment
- [ ] Landing zones (awareness) `Important`
- [ ] Shared responsibility for AI services
- [ ] Portable and provider-specific parts
- [ ] Avoiding accidental lock-in
- [ ] Multi-cloud: good and bad reasons

**Validate yourself:**

1. *Explain:* Why can the choice of region change an AI architecture?
2. *Do:* Fill in a table for object storage, managed models, container platform, secrets, queue, relational database and vector search on three clouds.

#### Managed model APIs `Core`

- [ ] Managed model APIs
- [ ] Amazon Bedrock
- [ ] Azure AI Foundry and Azure OpenAI deployments
- [ ] Vertex AI with Gemini and partner models
- [ ] On-demand vs provisioned throughput
- [ ] Token quotas and rate limits
- [ ] Cross-region inference
- [ ] Content filters
- [ ] Data use and retention terms
- [ ] Model lifecycle and retirement dates
- [ ] Task services for speech, vision, translation and documents
- [ ] Marketplace models `Important`

**Validate yourself:**

1. *Explain:* When is provisioned throughput worth it?
2. *Do:* Call the same prompt on two clouds' managed model services using identity-based authentication.

### 2. Compute

*Match the platform to start-up time, duration, state and hardware needs.*

#### Model deployment options `Core`

- [ ] Model deployment
- [ ] Managed endpoints (SageMaker, Azure ML, Vertex AI endpoints)
- [ ] Serverless inference
- [ ] Containers on managed platforms
- [ ] GPU containers
- [ ] Kubernetes with GPU nodes
- [ ] Batch inference jobs
- [ ] Instance families and accelerators
- [ ] Scale to zero and cold starts
- [ ] Choosing by traffic shape

**Validate yourself:**

1. *Explain:* When would you choose a managed endpoint over your own Kubernetes deployment?
2. *Apply:* Choose compute for: a small internal classifier used 50 times a day, an API with constant traffic, a nightly GPU job.

#### Serverless and containers `Core`

- [ ] Serverless AI workloads
- [ ] Function limits: duration, memory, package size and streaming
- [ ] Event-driven ingestion
- [ ] Containers
- [ ] Image registries
- [ ] Cloud Run, Container Apps, App Runner and ECS
- [ ] Concurrency settings for I/O-heavy services
- [ ] Connection pools in serverless
- [ ] Kubernetes
- [ ] When Kubernetes is justified
- [ ] GPU scheduling on Kubernetes

**Validate yourself:**

1. *Explain:* Why can an async container with concurrency 80 be cheaper than functions for an LLM gateway?
2. *Do:* Deploy a container service and test streaming, the request timeout and concurrency with 50 parallel calls.

### 3. Data services

*The model is replaceable. The data layer is where your system lives.*

#### Storage, databases and search `Core`

- [ ] Data storage
- [ ] Object storage
- [ ] Lifecycle rules and versioning
- [ ] Event notifications
- [ ] Managed databases
- [ ] PostgreSQL with pgvector on each cloud
- [ ] NoSQL for sessions and state
- [ ] Vector search services: OpenSearch, Azure AI Search, Vertex AI Vector Search
- [ ] Managed RAG services and their limits
- [ ] Caches
- [ ] Encryption at rest and customer-managed keys
- [ ] Backups
- [ ] Data residency
- [ ] Transfer cost between zones and regions

**Validate yourself:**

1. *Explain:* Which questions decide between a managed knowledge base and your own pipeline?
2. *Do:* Build an event-driven flow: a file arrives in object storage, a queue receives an event, and a worker processes it once.

### 4. Identity, secrets and networking

*Most serious cloud incidents are identity mistakes, not exotic attacks.*

#### Identity and secrets `Core`

- [ ] Identity and access management
- [ ] Roles for workloads instead of keys
- [ ] Managed identities and workload identity federation
- [ ] Least privilege for model access
- [ ] Separating deploy and run permissions
- [ ] Secrets management
- [ ] Rotation
- [ ] Short-lived credentials in CI
- [ ] Per-user authorisation behind a service identity
- [ ] Audit logs
- [ ] Policy guardrails at organisation level `Important`

**Validate yourself:**

1. *Explain:* Why use workload identity federation for GitHub Actions?
2. *Do:* Write a minimal policy that lets a service call exactly one model and read one bucket prefix.

#### Networking `Core`

- [ ] Networking for AI services
- [ ] Private endpoints
- [ ] Virtual networks and subnets
- [ ] Private access to model APIs
- [ ] Egress control and allow-lists
- [ ] DNS for private endpoints
- [ ] Load balancers and streaming timeouts
- [ ] Web application firewall
- [ ] TLS everywhere
- [ ] Cost of NAT and data transfer
- [ ] Hybrid connections to on-premises data `Important`

**Validate yourself:**

1. *Explain:* What does a private endpoint change when calling a managed model?
2. *Do:* Explain with a diagram how a container without internet access reaches object storage, secrets and the model API.

### 5. Operations

*A cloud AI system needs the same discipline as any service, plus token and GPU economics.*

#### Monitoring and logging `Core`

- [ ] Monitoring
- [ ] Logging
- [ ] Cloud-native tools vs OpenTelemetry
- [ ] Model invocation logs and sensitive content
- [ ] Dashboards per environment
- [ ] Quota usage alerts
- [ ] GPU metrics
- [ ] Synthetic checks
- [ ] Retention and cost of logs
- [ ] Central security logs

**Validate yourself:**

1. *Explain:* Why do you need an alert on quota usage in addition to errors?
2. *Do:* Create an alert for tokens per minute at 70% of the limit and test it with a load script.

#### Cost optimization `Core`

- [ ] Cost optimization
- [ ] Cost model of an AI system: tokens, GPU hours, search units, storage, transfer and logs
- [ ] Tagging and cost allocation
- [ ] Budgets and automated limits
- [ ] On-demand, reserved and spot pricing
- [ ] Idle resources
- [ ] Environment schedules
- [ ] Cheaper models and caching
- [ ] Forecasting with unit costs
- [ ] Reviewing cost in architecture decisions

**Validate yourself:**

1. *Explain:* Which AI resources are typically expensive while nobody uses them?
2. *Do:* Build a monthly cost estimate for a RAG system with 50,000 questions and 2 million chunks.

### 6. Security and resilience

*Design for misuse, for failure and for recovery before the first customer.*

#### Cloud security for AI `Core`

- [ ] Security baseline
- [ ] Threat model for a cloud AI system
- [ ] Data classification
- [ ] Encryption in transit and at rest
- [ ] Key management
- [ ] Public exposure checks
- [ ] Container and dependency scanning
- [ ] Protecting model artefacts
- [ ] Rate limits against cost attacks
- [ ] Incident response in the cloud
- [ ] Compliance evidence `Important`

**Validate yourself:**

1. *Explain:* What is a cost attack on an LLM endpoint, and how do you limit it?
2. *Do:* Review an architecture with ten security questions and list the three most serious gaps.

#### Disaster recovery `Important`

- [ ] Disaster recovery
- [ ] Recovery time and recovery point objectives
- [ ] What to back up: documents, database, prompts, evaluation sets, configuration
- [ ] Rebuilding an index vs restoring it
- [ ] Multi-zone and multi-region
- [ ] Second model in another region
- [ ] Failover tests
- [ ] Runbooks
- [ ] Cost of standby

**Validate yourself:**

1. *Explain:* Why is a vector index often treated differently from a database in recovery plans?
2. *Do:* Delete a test environment and restore it from code and backups while measuring time.

### 7. Delivery

*If it is not in code, it does not exist.*

#### Infrastructure as Code `Core`

- [ ] Infrastructure as Code
- [ ] Terraform: providers, resources, state and modules
- [ ] Remote state and locking
- [ ] Variables per environment
- [ ] Plan review
- [ ] Drift detection
- [ ] Policy checks
- [ ] Importing existing resources
- [ ] Alternatives: Bicep, CloudFormation, CDK and Pulumi (awareness) `Optional`
- [ ] Handling secrets in state
- [ ] Destroying safely

**Validate yourself:**

1. *Explain:* Why must Terraform state be protected like a secret?
2. *Do:* Create two environments from one module with different sizes.

#### CI/CD for AI in the cloud `Core`

- [ ] CI/CD for AI
- [ ] Build, scan, sign and push images
- [ ] Plan and apply with approval
- [ ] Deploying prompts and indexes
- [ ] Evaluation as a deployment step
- [ ] Canary support of the platform
- [ ] Database and index migrations
- [ ] Rollback across application, prompt and index
- [ ] Ephemeral test environments `Important`
- [ ] Production architecture review checklist

**Validate yourself:**

1. *Explain:* What must a rollback of a cloud RAG application consider besides the container image?
2. *Do:* Extend a pipeline so that it creates a temporary environment, runs ten evaluation cases and removes it.

## Practical exercises

- Draw one RAG architecture on all three clouds with service names, then mark the parts that are portable
- Deploy a small API with managed identity and no stored keys
- Write Terraform for storage, database, identity and one container service, then destroy and recreate the environment
- Set a budget alert and trigger it deliberately in a sandbox account
- Build Project 14 (Cloud-Deployed RAG Application)

## Assessments

- Multiple choice (19 questions): `assessments/mcq/15-cloud-ai.md`
- Interview questions (10): `assessments/interview/15-cloud-ai.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/15-cloud-ai.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/15-cloud-ai.md`

## Related projects

- Project 14 — Cloud-Deployed RAG Application: `projects/14-cloud-ai-deployment/README.md`

## Completion criteria

- [ ] All 140 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 26 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can design one AI system three times, once per cloud, and explain what stays the same, what changes, and what it costs.
