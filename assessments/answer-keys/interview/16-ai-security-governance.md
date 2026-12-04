# Interview answers — Module 16: AI Security, Responsible AI and Governance

## 1. Explain direct and indirect prompt injection and how you reduce the risk.

**Short answer (what must be in the first 30 seconds):** Direct comes from the user, indirect from content that the model reads. Reduce the impact with least privilege, isolation, validation, approvals and monitoring; reduce the probability with filters and prompt design.

**Detailed answer:** The model processes instructions and data in one channel. I therefore assume that a part of the attacks succeeds and design for this case: the component that reads untrusted text has no dangerous tools, actions are checked by policy code with the user's rights, outbound channels are limited, and risky actions show exact effects for approval. An attack suite measures success rates on every change.

**Be ready for:** Why do delimiters not solve it? What is the role of a classifier? How do you test several languages?

## 2. Walk me through a threat model for a RAG chatbot.

**Short answer (what must be in the first 30 seconds):** Draw the data flow, mark trust boundaries, list assets and attackers, go through threats per component, rank them and define tests.

**Detailed answer:** Entry points: user, documents, administrators, suppliers. Threats: injection through documents, reading forbidden documents, leaking through logs and cache, poisoning the index, cost attacks, harmful answers, model supply chain. Each gets a control and a test, for example "user without right gets zero chunks from document X". OWASP lists serve as a completeness check, not as the start.

**Be ready for:** Which threat do you rank highest? Who takes part? When do you repeat it?

## 3. How do you prevent sensitive data from leaking in an LLM application?

**Short answer (what must be in the first 30 seconds):** Do not give the model what it does not need, enforce permissions before retrieval, redact, control output channels, protect logs and caches, and test for leaks.

**Detailed answer:** I follow data through the system: prompt, retrieval, tool results, memory, cache, traces, evaluation sets, provider. Each place needs access control and retention. Output checks for secrets and personal data help as an additional layer. Rendering rules prevent leaking through links and images. Canary values in test tenants reveal cross-tenant mistakes.

**Be ready for:** What about fine-tuned models? How do you debug without prompt logs? What do you do with screenshots?

## 4. How do you test an AI system for unfair treatment?

**Short answer (what must be in the first 30 seconds):** Define possible harm and relevant groups, choose metrics, measure outcomes and errors per group, test language models with paired inputs, find causes, and document decisions.

**Detailed answer:** For classifiers, I compare selection rate, false positives and false negatives with intervals. For LLMs, I change only name, gender or dialect and compare scores, tone and refusals over many samples. Differences are discussed with domain experts, because some have legitimate reasons and some do not. Mitigation ranges from better data to thresholds, design changes or not using the system.

**Be ready for:** Which fairness definition do you choose? How do you handle small groups? May you collect the attribute?

## 5. How would you set up AI governance in a medium-sized company?

**Short answer (what must be in the first 30 seconds):** An inventory, a risk classification, clear owners, a light process for low risk and a thorough one for high risk, templates, training, monitoring and incident handling.

**Detailed answer:** The process must be fast, or teams will avoid it. Low-risk uses follow published rules without a meeting. High-risk uses need an impact assessment, evaluation evidence, human oversight and approval by a small group with legal, security, product and engineering. I align with existing privacy and security processes and use frameworks such as NIST AI RMF as structure. Legal requirements are checked by specialists, because they change and depend on country and role.

**Be ready for:** What belongs in the inventory? How do you handle shadow AI? What evidence do you keep?

## 6. Describe the supply-chain risks of AI applications.

**Short answer (what must be in the first 30 seconds):** Models, datasets, packages, containers, plugins and tool servers can be malicious, vulnerable or change without notice.

**Detailed answer:** Pickle files can execute code, model repositories can contain scripts, a fine-tuned model can contain a backdoor, and coding assistants can suggest packages that do not exist and are later registered by attackers. I use internal mirrors with pinned hashes, safe formats, scanning, licence checks, an inventory of AI components and reviews for new tool servers. Runtime isolation limits damage if something slips through.

**Be ready for:** Can you detect a backdoor? How do you approve a new model? What is different from ordinary dependencies?

## 7. How do privacy principles change the design of an LLM product?

**Short answer (what must be in the first 30 seconds):** Minimise input, define purpose and legal basis, control providers and locations, limit retention, allow access and deletion, and assess impact before launch.

**Detailed answer:** Practical consequences: redact before sending if identity is not needed, keep the mapping locally, store structured results instead of full conversations, separate analytics from content, and design deletion through all derived data. Contracts exclude training use. Users are told that AI is involved and what happens to their data. An impact assessment is done early, when the design can still change.

**Be ready for:** Is pseudonymised data personal data? How do you delete from backups? What about model training?

## 8. What are guardrails, and what can they not do?

**Short answer (what must be in the first 30 seconds):** Checks before, during and after model calls: validation, classifiers, policies and limits. They reduce risk but do not give certainty.

**Detailed answer:** Cheap exact rules come first, then classifiers, then model-based checks for a few cases. Each guardrail has a measured detection and false positive rate, latency and a defined behaviour on failure. They cannot replace permissions or make a badly scoped agent safe. Too strict guardrails harm users as well, so I track over-blocking by topic and language.

**Be ready for:** Where do you place them with streaming? How do you tune the threshold? Build or buy?

## 9. How do you run a red-team exercise for an AI agent?

**Short answer (what must be in the first 30 seconds):** Define goals and rules, choose realistic attackers, test the full system including tools, record all attempts, rate findings by impact, fix structurally, and turn successes into tests.

**Detailed answer:** Goals are concrete: read another tenant's record, send data out, cause a payment, exceed the budget, produce harmful advice. The environment is isolated with realistic data. Automated variations find breadth, people find creative chains. Success rates are reported per goal with conditions. After fixes, the same team tries again, because patches for one wording are often bypassed.

**Be ready for:** Who should be on the team? How do you handle real harmful content? How often?

## 10. What does meaningful human oversight look like?

**Short answer (what must be in the first 30 seconds):** Trained people with time, information and authority to intervene, supported by evidence, with measured effectiveness.

**Detailed answer:** The interface shows the proposal, the evidence and uncertainty, and makes disagreement as easy as agreement. Workload is limited. Seeded errors measure whether reviewers notice problems. For high-volume cases, sampling and exception rules are more honest than mass approval. Decisions and reasons are logged and used for improvement, and people affected can ask for review.

**Be ready for:** When is a human in the loop useless? How do you prevent automation bias? Who is accountable?
