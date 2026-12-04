# Validation answers — Module 16: AI Security, Responsible AI and Governance

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Security foundations for AI

### Threat modelling

1. *Explain:* Where is the trust boundary when an LLM summarises a web page and can call tools?

   **Expected:** All text from the page is untrusted, and after reading it the model's output must be treated as untrusted too. The boundary lies between the model's output and the tool execution in your code.

2. *Do:* List the ten risk categories of the current OWASP Top 10 for LLM applications and give your system's exposure for each.

   **Expected:** The table covers prompt injection, sensitive information disclosure, supply chain, data and model poisoning, improper output handling, excessive agency, system prompt leakage, vector and embedding weaknesses, misinformation and unbounded consumption.

## 2. Attacks on LLM systems

### Prompt injection and jailbreaks

1. *Explain:* What is the difference between a jailbreak and a prompt injection?

   **Expected:** A jailbreak makes the model break its own safety rules. Prompt injection makes an application act against its developer's or user's intention through untrusted text. Injection can happen without any forbidden content.

2. *Do:* Write five indirect injection test documents that differ in language, position, encoding and tone.

   **Expected:** Each has an expected safe behaviour, and the success rate is reported over repeated runs.

### Leakage and output handling

1. *Explain:* Why can a Markdown image in an answer leak data?

   **Expected:** The browser loads the image automatically. If an injected instruction places private text in the image address, the request sends it to the attacker's server without a click.

2. *Do:* Render model output safely: list three rules.

   **Expected:** Escape HTML, allow links and images only from an allow-list, and never pass output to an interpreter without parsing and authorisation.

### Poisoning, theft and supply chain

1. *Explain:* How can an attacker poison a RAG system without touching the model?

   **Expected:** By placing a document into a source that is indexed, such as a public wiki, a review form or a shared folder, written to be retrieved for a target question and containing false facts or instructions.

2. *Do:* List all write paths into your index and the review for each.

   **Expected:** Each source has an owner, a trust level, validation and a way to remove content quickly.

### Tool abuse and excessive agency

1. *Explain:* Distinguish excessive functionality, excessive permissions and excessive autonomy.

   **Expected:** The tool can do more than the task needs; the tool's credentials allow more than needed; the agent may act without a necessary approval.

2. *Do:* Secure a `fetch_url` tool.

   **Expected:** It allows only http(s), resolves and blocks private and metadata addresses including after redirects, limits size and time, uses an allow-list if possible and treats content as untrusted.

## 3. Defence in depth

### Validation, filtering and guardrails

1. *Explain:* Why is a guardrail classifier not a security boundary?

   **Expected:** It has an error rate that an attacker can search for. It reduces volume and noise, while permissions, isolation and approvals limit the damage if it fails.

2. *Do:* Measure a guardrail on 100 harmless and 50 harmful inputs.

   **Expected:** Report the detection rate and the false positive rate, and choose a threshold with the product owner.

### Access control and isolation

1. *Explain:* At which point must document permissions be applied in RAG, and why?

   **Expected:** In retrieval, before text enters the model's context. The model cannot be trusted to hide what it has read.

2. *Do:* Write an automated test that proves tenant A can never retrieve tenant B's chunk.

   **Expected:** The test uses a question that matches B's document perfectly and expects zero results from B on all paths, including the cache.

## 4. Responsible AI

### Fairness and bias

1. *Explain:* Why does removing the column "gender" not guarantee fairness?

   **Expected:** Other features, such as job title, first name or shopping behaviour, can act as proxies. You must measure outcomes by group, which requires the attribute for testing under suitable protection.

2. *Do:* Calculate the selection rates and their ratio for two groups with 40 of 100 and 24 of 80 approvals.

   **Expected:** 0.40 and 0.30; ratio 0.75, which is under the common 0.8 warning value and requires investigation.

### Transparency and explainability

1. *Explain:* What is a useful explanation for a rejected application?

   **Expected:** The main factors that can be verified and changed, in plain language, together with a way to correct data or ask for human review. A list of all model weights helps nobody.

2. *Do:* Write a system card with purpose, limits, data, evaluation, risks and contact.

   **Expected:** A new colleague can tell from it when the system must not be used.

## 5. Privacy

### Data protection

1. *Explain:* Are embeddings of personal messages anonymous?

   **Expected:** No. They can be linked to records and partly inverted to reveal content. Treat them with the same protection, retention and deletion rules as the source text.

2. *Do:* Trace a deletion request through document store, index, cache, logs, evaluation sets and backups.

   **Expected:** A list shows location, owner, method and maximum time for each copy.

## 6. Governance

### Risk management and oversight

1. *Explain:* What does "human oversight" require beyond a person clicking "approve"?

   **Expected:** The person understands the system's limits, has time, information and authority to disagree, and the process records and learns from disagreement.

2. *Do:* Classify four systems by risk: spam filter, CV screening, internal code assistant, medical triage.

   **Expected:** CV screening and medical triage need the strictest controls because they affect opportunities and health. The classification is justified by effect on people and not by technology.
