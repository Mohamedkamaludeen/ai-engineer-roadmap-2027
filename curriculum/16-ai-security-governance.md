# Module 16 — AI Security, Responsible AI and Governance

Protect AI systems against injection, leakage, poisoning and tool abuse, treat people fairly, protect personal data, and produce the evidence that governance requires.

**Stage:** Production AI Engineer · **Milestone:** You can threat-model an AI system, build layered defences in code, and explain its risks and controls to engineers, lawyers and executives.

## Learning objectives

- Threat-model LLM, RAG and agent systems using current OWASP guidance
- Implement defence in depth against direct and indirect prompt injection
- Prevent sensitive-data leakage across prompts, logs, memory, caches and models
- Measure and reduce unfair treatment and explain decisions appropriately
- Apply privacy principles: minimisation, purpose, retention and deletion
- Set up governance: risk classification, documentation, human oversight and audit trails

## Prerequisites

- Modules 08, 09 and 11: prompts, retrieval and agents
- Module 15: identity, networking and secrets
- Web security basics: authentication, authorisation, injection and output encoding

## What changes for a software engineer

**You can reuse:**

- OWASP thinking, least privilege, input validation and secure coding are the foundation
- Incident response and audit logging processes can be extended, not reinvented

**You need to extend:**

- The model is a confused deputy: it holds your privileges and listens to strangers
- There is no complete filter for natural language, so controls must hold even when the model is deceived
- Harm includes unfairness and misinformation, not only breaches

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Security foundations for AI

*Start from assets and attackers, not from tools.*

#### Threat modelling `Core`

- [ ] Assets: data, actions, money, reputation, model
- [ ] Trust boundaries in LLM systems
- [ ] Attackers: user, third-party content, supplier, insider
- [ ] Data-flow diagrams with model and tools
- [ ] Relevant OWASP guidance for LLM applications
- [ ] OWASP guidance for agentic applications `Important`
- [ ] MITRE ATLAS (awareness) `Important`
- [ ] Abuse cases
- [ ] Ranking by likelihood and impact
- [ ] Security requirements as tests
- [ ] Revisiting after each new capability

**Validate yourself:**

1. *Explain:* Where is the trust boundary when an LLM summarises a web page and can call tools?
2. *Do:* List the ten risk categories of the current OWASP Top 10 for LLM applications and give your system's exposure for each.

### 2. Attacks on LLM systems

*Know how each attack works well enough to write its test.*

#### Prompt injection and jailbreaks `Core`

- [ ] Prompt injection
- [ ] Direct injection
- [ ] Indirect prompt injection
- [ ] Hidden text, images and encoded instructions
- [ ] Multi-turn manipulation
- [ ] Jailbreaks
- [ ] Difference between jailbreak and injection
- [ ] System prompt leakage
- [ ] Payloads in tool results and file names
- [ ] Why filters fail
- [ ] Instruction hierarchy and its limits
- [ ] Measuring attack success rate

**Validate yourself:**

1. *Explain:* What is the difference between a jailbreak and a prompt injection?
2. *Do:* Write five indirect injection test documents that differ in language, position, encoding and tone.

#### Leakage and output handling `Core`

- [ ] Sensitive data leakage
- [ ] Training data memorisation
- [ ] Cross-tenant leaks through caches, memory and logs
- [ ] Leakage through URLs and images in rendered output
- [ ] Insecure output handling
- [ ] Model output as HTML, SQL, shell or code
- [ ] Output encoding
- [ ] Secrets in prompts
- [ ] System prompt is not a secret store
- [ ] Canary tokens `Important`

**Validate yourself:**

1. *Explain:* Why can a Markdown image in an answer leak data?
2. *Do:* Render model output safely: list three rules.

#### Poisoning, theft and supply chain `Important`

- [ ] Data poisoning
- [ ] Backdoored models
- [ ] RAG poisoning
- [ ] Who may write into the index
- [ ] Model extraction
- [ ] Membership inference (awareness) `Advanced`
- [ ] Supply-chain risks: models, datasets, packages, MCP servers
- [ ] Unsafe deserialisation
- [ ] Signed artefacts and provenance
- [ ] Invented package names
- [ ] Vetting and pinning
- [ ] AI bill of materials

**Validate yourself:**

1. *Explain:* How can an attacker poison a RAG system without touching the model?
2. *Do:* List all write paths into your index and the review for each.

#### Tool abuse and excessive agency `Core`

- [ ] Tool abuse
- [ ] Excessive agent permissions
- [ ] Excessive functionality, permissions and autonomy
- [ ] Confused deputy problem
- [ ] Server-side request forgery through fetch tools
- [ ] Code execution sandboxes
- [ ] Unbounded consumption and cost attacks
- [ ] Chained actions
- [ ] Limits per user, session and tool

**Validate yourself:**

1. *Explain:* Distinguish excessive functionality, excessive permissions and excessive autonomy.
2. *Do:* Secure a `fetch_url` tool.

### 3. Defence in depth

*Assume that every single layer fails sometimes.*

#### Validation, filtering and guardrails `Core`

- [ ] Input validation
- [ ] Length, type and encoding limits
- [ ] Output validation
- [ ] Schema and business rules
- [ ] Content filtering
- [ ] Moderation models
- [ ] Guardrails: rules, classifiers and model checks
- [ ] Fail closed or open
- [ ] Latency and false positives
- [ ] Grounding checks
- [ ] Policy engine for actions
- [ ] Testing guardrails
- [ ] Guardrail libraries and cloud features (awareness) `Important`

**Validate yourself:**

1. *Explain:* Why is a guardrail classifier not a security boundary?
2. *Do:* Measure a guardrail on 100 harmless and 50 harmful inputs.

#### Access control and isolation `Core`

- [ ] Access control
- [ ] Authentication and authorisation around AI features
- [ ] Permission-aware retrieval
- [ ] Tenant isolation
- [ ] Delegated user rights for tools
- [ ] Separation of reading and acting
- [ ] Sandboxing
- [ ] Egress control
- [ ] Secrets management
- [ ] Audit trails
- [ ] Detecting abuse
- [ ] Incident response for AI systems

**Validate yourself:**

1. *Explain:* At which point must document permissions be applied in RAG, and why?
2. *Do:* Write an automated test that proves tenant A can never retrieve tenant B's chunk.

### 4. Responsible AI

*Systems can be secure and still harm people.*

#### Fairness and bias `Core`

- [ ] Responsible AI
- [ ] Fairness
- [ ] Bias
- [ ] Sources: data, labels, design, use
- [ ] Protected characteristics and proxies
- [ ] Group metrics: selection rate, error rates
- [ ] Conflicting fairness definitions
- [ ] Testing LLMs with paired inputs
- [ ] Mitigation before, during and after training
- [ ] Accessibility and language coverage
- [ ] Involving affected people

**Validate yourself:**

1. *Explain:* Why does removing the column "gender" not guarantee fairness?
2. *Do:* Calculate the selection rates and their ratio for two groups with 40 of 100 and 24 of 80 approvals.

#### Transparency and explainability `Important`

- [ ] Transparency
- [ ] Telling users that AI is involved
- [ ] Explainability
- [ ] Global and local explanations
- [ ] SHAP values and limits
- [ ] Explanations for LLM outputs: sources instead of stated reasoning
- [ ] Model and system cards
- [ ] Confidence communication
- [ ] Contesting a decision
- [ ] Labelling synthetic content

**Validate yourself:**

1. *Explain:* What is a useful explanation for a rejected application?
2. *Do:* Write a system card with purpose, limits, data, evaluation, risks and contact.

### 5. Privacy

*Personal data in AI systems spreads quickly: prompts, embeddings, logs, traces, fine-tuning sets and caches.*

#### Data protection `Core`

- [ ] Privacy
- [ ] Data protection principles
- [ ] PII
- [ ] Detection and redaction
- [ ] Pseudonymisation vs anonymisation
- [ ] Data minimisation
- [ ] Purpose limitation and legal basis
- [ ] Data retention
- [ ] Deletion across copies
- [ ] Embeddings can contain personal data
- [ ] Third-party processors and training use
- [ ] International transfers
- [ ] Data protection impact assessment
- [ ] Differential privacy (awareness) `Optional`

**Validate yourself:**

1. *Explain:* Are embeddings of personal messages anonymous?
2. *Do:* Trace a deletion request through document store, index, cache, logs, evaluation sets and backups.

### 6. Governance

*Governance is how an organisation makes these decisions repeatable and accountable.*

#### Risk management and oversight `Core`

- [ ] Governance
- [ ] AI risk management
- [ ] Inventory of AI systems
- [ ] Risk classification
- [ ] Roles and accountability
- [ ] Human oversight
- [ ] Approval process proportional to risk
- [ ] NIST AI Risk Management Framework
- [ ] ISO/IEC 42001 (awareness) `Important`
- [ ] EU AI Act: risk-based approach and roles
- [ ] Documentation and evidence
- [ ] Change management
- [ ] Supplier assessment
- [ ] Acceptable-use policy
- [ ] Incident reporting
- [ ] Keeping up with legal change

**Validate yourself:**

1. *Explain:* What does "human oversight" require beyond a person clicking "approve"?
2. *Do:* Classify four systems by risk: spam filter, CV screening, internal code assistant, medical triage.

## Practical exercises

- Write a threat model with at least 12 threats for a RAG assistant with one write tool
- Build a regression suite of 30 attacks and run it on each change
- Trace one personal data item through your whole system, including logs and backups
- Write a system card for a feature you built
- Complete the security review checklist of Projects 10, 13 and 15

## Assessments

- Multiple choice (20 questions): `assessments/mcq/16-ai-security-governance.md`
- Interview questions (10): `assessments/interview/16-ai-security-governance.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/16-ai-security-governance.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/16-ai-security-governance.md`

## Completion criteria

- [ ] All 128 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 22 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can threat-model an AI system, build layered defences in code, and explain its risks and controls to engineers, lawyers and executives.
