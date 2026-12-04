# Interview answers — Module 15: Cloud AI Engineering

## 1. Design a RAG application on a cloud of your choice and translate it to another cloud.

**Short answer (what must be in the first 30 seconds):** Storage with events, ingestion workers, a database with vectors, a managed model, a container API with identity, a gateway with authentication, and observability. The roles stay; names, identity and limits change.

**Detailed answer:** On AWS: S3, SQS, ECS or Lambda workers, RDS PostgreSQL with pgvector, Bedrock, ECS behind a load balancer, Cognito or an existing identity provider, CloudWatch with OpenTelemetry. On Azure: Blob Storage, Service Bus or Event Grid, Container Apps, PostgreSQL Flexible Server, Azure AI Foundry models, Entra ID, Application Insights. Portable parts are containers, SQL, prompts, evaluation and Terraform structure. Provider-specific parts are identity, events and model features.

**Be ready for:** Which part is hardest to port? Where do you keep tenants apart? What does it cost at low use?

## 2. How do you handle secrets and identity for an AI service?

**Short answer (what must be in the first 30 seconds):** Use workload identities instead of keys, keep unavoidable secrets in a secret manager with rotation, grant least privilege, and separate deploy from run permissions.

**Detailed answer:** The service role can call specific models and read specific data. User authorisation is checked in the application and passed to tools, because the service role alone does not know the user. CI uses federated short-lived credentials. Third-party keys are fetched at start-up or on rotation and never appear in logs, images or prompts.

**Be ready for:** How do you rotate without downtime? What if a key leaks? How do you audit model access?

## 3. How do you choose between managed model API, managed endpoint and self-hosting in the cloud?

**Short answer (what must be in the first 30 seconds):** By model need, data terms, traffic shape, latency, team skills and cost at real utilisation.

**Detailed answer:** The managed API is the default: no capacity management and strong models. A managed endpoint fits custom or fine-tuned models without operating GPUs. Self-hosting on Kubernetes pays off with constant high load, special control or several adapters. I compare total cost including idle time, people and upgrades, and keep the same internal interface to change later.

**Be ready for:** What is the break-even method? How do you plan for GPU shortage? How do you handle model retirement?

## 4. How do you control the cost of an AI workload in the cloud?

**Short answer (what must be in the first 30 seconds):** Estimate per unit, tag by feature and tenant, set budgets and technical limits, remove idle capacity, and review cost with each architecture change.

**Detailed answer:** Cost drivers are tokens, GPU hours, minimum sizes of search services, data transfer and logs. I publish cost per successful task, so that product decisions can consider it. Budgets only inform, so hard limits are implemented in the application: maximum tokens, quotas per tenant and automatic switch-off of development environments.

**Be ready for:** What do you do about a sudden peak? When do you commit to reservations? How do you allocate shared costs?

## 5. How do you build a private AI architecture without public endpoints?

**Short answer (what must be in the first 30 seconds):** Private subnets, private endpoints for storage, secrets, database and model API, controlled egress, private DNS and access through a gateway with identity.

**Detailed answer:** Inbound traffic comes through a firewall and a gateway with authentication or only through a company network. Outbound traffic is denied by default and allowed for named destinations. Build pipelines use private registries or runners in the network. I test it by checking that a container cannot reach the internet and that model access from outside is refused. Costs and operational effort of private endpoints are part of the decision.

**Be ready for:** What breaks most often? How do developers work with it? Does it replace encryption?

## 6. How do you structure Terraform for an AI platform?

**Short answer (what must be in the first 30 seconds):** Small modules by responsibility, separate state per environment and lifecycle, remote encrypted state with locking, reviewed plans and policy checks.

**Detailed answer:** Long-lived data resources are separated from frequently changing services, so that an application change cannot threaten the database. Environments differ only in variables. Model deployments, quotas and alerts are also code. Plans are posted in pull requests; apply runs with a federated identity and approval for production. Drift detection runs regularly.

**Be ready for:** How do you manage secrets? How do you import existing resources? When would you use another tool?

## 7. What does disaster recovery mean for an AI application?

**Short answer (what must be in the first 30 seconds):** Restore data, configuration, indexes and model access within agreed objectives, and test it.

**Detailed answer:** I classify components: source documents, transactions and evaluation data must be backed up; the index can be rebuilt if time allows; prompts and infrastructure are in Git; models depend on provider and region, so a second approved model or region is prepared and evaluated. Quotas in the recovery region must exist in advance. A yearly paper exercise is not enough; I delete and rebuild a test environment.

**Be ready for:** What are RTO and RPO? What is the cheapest acceptable standby? Who declares the disaster?

## 8. Which signals do you monitor in the cloud beyond CPU and memory?

**Short answer (what must be in the first 30 seconds):** Tokens and requests against quotas, latency of model and search, queue age, GPU use, cost per hour, error types, and security events.

**Detailed answer:** Quota alerts come before the limit is reached. Queue age shows delayed ingestion better than queue length. Synthetic questions test the full path every few minutes, including an answer check. Security logs show unusual data reads or model calls outside working hours. All signals carry environment and release id.

**Be ready for:** How do you limit the cost of logs? Where do you store prompts? Which alerts wake someone?

## 9. Serverless, containers or Kubernetes for an LLM-backed API?

**Short answer (what must be in the first 30 seconds):** A managed container service is often the best start: streaming, high concurrency, little operation. Functions suit short events; Kubernetes suits many services or GPUs with existing skills.

**Detailed answer:** LLM calls are long and mostly waiting, so concurrency per instance matters more than CPU. Function platforms may limit duration, streaming or package size. Kubernetes brings control and operating cost. I also check private networking, scale to zero, regions and the team's experience.

**Be ready for:** How do you handle cold starts? Where do background jobs run? How do you test limits?

## 10. Is multi-cloud a good strategy for AI?

**Short answer (what must be in the first 30 seconds):** Only for a concrete reason such as regulation, a decisive model advantage or an acquisition. Otherwise portability at the right seams is better than running everywhere.

**Detailed answer:** Running the same system on two clouds doubles operations and leads to the lowest common denominator. I keep options open through containers, SQL, own prompts and evaluation, and a model interface. A second model provider for fallback can be useful without moving the rest. Data gravity and transfer costs usually decide where computation should be.

**Be ready for:** What is data gravity? How do you measure portability? What would you never abstract?
