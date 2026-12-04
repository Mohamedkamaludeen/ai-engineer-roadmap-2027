# Module 18 — AI System Design and Architecture

Combine everything into architectures you can defend: clear requirements, honest estimates, deliberate trade-offs, evaluation and failure handling designed in from the first diagram.

**Stage:** Production AI Engineer · **Milestone:** You can lead a 45-minute AI system design discussion, from vague request to numbers, architecture, risks and release plan.

## Learning objectives

- Turn a vague request into functional, quality, cost, latency, safety and data requirements
- Choose between classical ML, LLM, RAG, agents and hybrids with reasons
- Estimate tokens, concurrency, GPU memory, storage and monthly cost quickly
- Design data, retrieval, inference, agent, evaluation and monitoring architectures that fit together
- Handle multi-tenancy, rate limits, queues, streaming, caching, failover and human approval
- Present and defend trade-offs under questioning

## Prerequisites

- Modules 08, 09, 11, 13, 14, 15 and 16
- Experience in designing distributed systems

## What changes for a software engineer

**You can reuse:**

- Requirements, estimation, APIs, data models, consistency and failure analysis are the same craft
- Your usual diagrams remain valid; add evaluation, model and data-flow views

**You need to extend:**

- Quality is a requirement with a number and a measurement method
- Non-determinism and untrusted content influence the component boundaries
- Unit economics are dominated by tokens or GPU time, so estimate them early

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Requirements and framing

*Most weak AI designs fail in the first five minutes, because nobody defined "good".*

#### AI system requirements `Core`

- [ ] AI system requirements
- [ ] Users, job and decision supported
- [ ] Functional requirements
- [ ] Non-functional requirements
- [ ] Quality targets with measurement
- [ ] Cost of errors
- [ ] Latency expectations
- [ ] Volume and growth
- [ ] Data availability, rights and freshness
- [ ] Safety, privacy and compliance
- [ ] Human role
- [ ] Out-of-scope decisions
- [ ] Assumptions and open questions
- [ ] Success metrics
- [ ] A non-AI baseline

**Validate yourself:**

1. *Explain:* Which five questions do you ask first when someone wants "an AI assistant for our customers"?
2. *Do:* Write measurable requirements for an internal policy assistant.

#### Choosing the approach `Core`

- [ ] Model selection
- [ ] Rules, classical ML, LLM, RAG, fine-tuning, agent
- [ ] Hybrid designs
- [ ] Build, buy or configure
- [ ] Decision tables
- [ ] Start simple and define the trigger for complexity
- [ ] Reversibility of decisions
- [ ] Architecture decision records

**Validate yourself:**

1. *Explain:* Why should an architecture record the trigger for the next level of complexity?
2. *Apply:* Choose an approach: route 40 types of requests; answer from 2 million documents with permissions; plan and execute refunds.

### 2. Estimation

*Rough numbers in two minutes prevent wrong designs in two months.*

#### Capacity and cost `Core`

- [ ] Estimating requests and peaks
- [ ] Tokens per request
- [ ] Monthly token cost
- [ ] Concurrency with Little's law
- [ ] GPU capacity planning
- [ ] Memory for weights and cache
- [ ] Throughput per GPU
- [ ] Vector storage calculation
- [ ] Cost estimation per user and per task
- [ ] Sensitivity: which assumption matters most
- [ ] Presenting ranges

**Validate yourself:**

1. *Explain:* Why present a cost estimate as a range with its main assumption?
2. *Do:* Estimate vector storage for 20 million chunks with 1024 dimensions in float32, and the effect of half precision.

#### Latency budgets `Core`

- [ ] Latency budgets
- [ ] Time to first token as a user metric
- [ ] Budget per component
- [ ] Sequential vs parallel work
- [ ] Tail latency with several dependencies
- [ ] What to show while waiting
- [ ] Moving work offline
- [ ] Deadline propagation

**Validate yourself:**

1. *Explain:* A request calls five services in parallel, each with a 1% chance of being slow. How often is the request slow?
2. *Do:* Divide a budget of 2 seconds to the first token for a RAG answer.

### 3. Core architectures

*Know a reference shape for each, then adapt it to the requirements.*

#### Data and RAG architecture `Core`

- [ ] Data pipeline design
- [ ] Ingestion, versioning and deletion
- [ ] RAG architecture
- [ ] Online and offline paths
- [ ] Index as derived store
- [ ] Permission model
- [ ] Freshness targets
- [ ] Feature pipelines for classical models
- [ ] Feedback data flow
- [ ] Lineage from answer to source

**Validate yourself:**

1. *Explain:* Why separate the offline and online path in a RAG architecture?
2. *Do:* Draw a RAG architecture with the path of a permission change.

#### Agent architecture `Core`

- [ ] Agent architecture
- [ ] Orchestrator, tools, state store and policy
- [ ] Separation of reading and acting
- [ ] Durable execution
- [ ] Human approval
- [ ] Tool gateway
- [ ] Sandbox
- [ ] Budgets
- [ ] Audit log
- [ ] Hand-over to people

**Validate yourself:**

1. *Explain:* Why place a policy component between agent and tools?
2. *Do:* Design the state machine of a refund agent.

#### Inference and serving architecture `Core`

- [ ] Model serving architecture
- [ ] Inference architecture
- [ ] Gateway, router and adapters
- [ ] Synchronous, streaming, queue-based processing and batch
- [ ] Dedicated vs shared capacity
- [ ] Prefix-aware routing `Advanced`
- [ ] Model versions side by side
- [ ] Caching layers
- [ ] Regional placement
- [ ] API vs self-hosted boundary

**Validate yourself:**

1. *Explain:* Why put a model gateway in front of all model calls in a larger company?
2. *Do:* Decide for five features whether they are synchronous, streaming, queued or batch.

### 4. Quality attributes

*These are the follow-up questions in every review and interview.*

#### Scalability, availability and reliability `Core`

- [ ] Scalability
- [ ] Availability
- [ ] Reliability
- [ ] Stateless services and externalised state
- [ ] Horizontal scaling and slow GPU starts
- [ ] Queue-based processing and backpressure
- [ ] Failover
- [ ] Model fallback
- [ ] Degraded modes
- [ ] Redundancy across zones and providers
- [ ] Consistency between index and source
- [ ] Idempotency
- [ ] Failure mode analysis

**Validate yourself:**

1. *Explain:* What is the availability of a chain of four required services with 99.9% each?
2. *Do:* Make a failure table for a RAG assistant.

#### Security and multi-tenancy `Core`

- [ ] Security in the design
- [ ] Multi-tenant AI systems
- [ ] Isolation levels: shared, partitioned, dedicated
- [ ] Rate limiting per tenant
- [ ] Noisy neighbours
- [ ] Tenant-specific models, prompts and indexes
- [ ] Cost allocation
- [ ] Trust boundaries in the diagram
- [ ] Data residency per tenant
- [ ] Deleting a tenant

**Validate yourself:**

1. *Explain:* Where can tenant data mix in an AI system, besides the database?
2. *Do:* Choose an isolation level for 2,000 small tenants and 3 banks.

### 5. Evaluation and operations by design

*Put these boxes into the first diagram, or they will never be built.*

#### Evaluation and monitoring architecture `Core`

- [ ] Evaluation architecture
- [ ] Offline datasets, runners and gates
- [ ] Online sampling and judges
- [ ] Feedback capture
- [ ] Experiment platform
- [ ] Monitoring architecture
- [ ] Traces, metrics and logs
- [ ] Quality dashboards
- [ ] Alerting and runbooks
- [ ] Release manifest
- [ ] Learning loop from production

**Validate yourself:**

1. *Explain:* Which components turn production failures into better releases?
2. *Do:* Add an evaluation path to an existing architecture diagram.

#### Trade-offs and communication `Core`

- [ ] Trade-off analysis
- [ ] Quality, cost, latency and risk
- [ ] Comparing options with criteria
- [ ] Saying what you would not build
- [ ] Phased delivery
- [ ] Risk register
- [ ] Diagrams for different readers
- [ ] Defending decisions
- [ ] Changing your mind with new information
- [ ] Design review checklist

**Validate yourself:**

1. *Explain:* How do you present a trade-off well?
2. *Do:* Explain one of your designs in five minutes to a non-technical listener.

### 6. Interview scenarios

*Practise with a timer: 5 minutes questions, 5 estimates, 20 design, 10 deep dive, 5 risks.*

#### Design scenarios `Important`

- [ ] Customer support assistant with order actions
- [ ] Enterprise search with permissions
- [ ] Document processing for insurance claims
- [ ] Code assistant for a private codebase
- [ ] Real-time content moderation
- [ ] Recommendation with LLM explanations
- [ ] Meeting assistant with summaries and tasks
- [ ] Multi-tenant AI platform with a gateway

**Validate yourself:**

1. *Explain:* Which structure do you follow in a system design interview?
2. *Apply:* Solve one scenario in 45 minutes and score yourself with the rubric in the practice section.

## Practical exercises

- Solve the eight scenarios at the end of this module, 45 minutes each, and record yourself explaining one
- Redesign a system you know with an AI feature and list what you would not build
- Create a one-page estimation sheet with the numbers you use most
- Review a colleague's AI design with the checklist from this module
- Write the architecture document for Project 15 before you code

## Assessments

- Multiple choice (19 questions): `assessments/mcq/18-ai-system-design.md`
- Interview questions (10): `assessments/interview/18-ai-system-design.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/18-ai-system-design.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/18-ai-system-design.md`

## Related projects

- Project 15 — Complete AI Engineer Capstone: Service Desk Copilot: `projects/15-final-capstone/README.md`

## Completion criteria

- [ ] All 123 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 24 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can lead a 45-minute AI system design discussion, from vague request to numbers, architecture, risks and release plan.
