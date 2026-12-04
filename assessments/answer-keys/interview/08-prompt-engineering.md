# Interview answers — Module 08: Prompt Engineering and LLM Application Development

## 1. How do you write and improve a production prompt?

**Short answer (what must be in the first 30 seconds):** Start from a clear specification and a test set, change one thing at a time, and measure pass rates on the whole set.

**Detailed answer:** I define task, audience, inputs, rules, output format and behaviour for missing information. I collect 20 to 50 realistic cases, including difficult ones, and write checks. Failures are grouped by cause: missing context, unclear rule, model limit or wrong expectation. The fix depends on the cause and is often not wording but better context, a schema or a moved responsibility into code.

**Be ready for:** When do you add examples? How do you avoid overfitting the test set? When do you stop?

## 2. How do you get reliable structured data from an LLM?

**Short answer (what must be in the first 30 seconds):** Use schema-constrained output where available, validate with typed models and business rules, repair once with the error, and treat the rest as explicit failures.

**Detailed answer:** The schema is also a prompt: field names and descriptions guide the model. I allow null or "unknown" so that the model is not forced to invent, and I ask for evidence quotes for critical fields and verify them in code. I monitor validity, repair rate and field-level accuracy on labelled samples.

**Be ready for:** What do you do with truncated output? How do you version the schema? Why are self-reported confidence scores weak?

## 3. Walk me through tool calling, including security.

**Short answer (what must be in the first 30 seconds):** Describe tools with schemas, receive a proposed call, validate and authorise in code, execute with the user's permissions, return a concise result and limit the loop.

**Detailed answer:** The model's arguments are untrusted input. I check types, ranges and ownership on the server, use the authenticated identity and not an id from the model, and require confirmation for irreversible actions. Errors are returned as short, actionable messages. Every call is logged with arguments, decision and result, and loops have limits on steps, time and cost.

**Be ready for:** How do you handle parallel calls? What if the model invents a tool? How do you test selection?

## 4. What is context engineering, and why does it matter more than wording?

**Short answer (what must be in the first 30 seconds):** Deciding what information enters the window at every step, in which form and order. Models fail more often from bad context than from bad phrasing.

**Detailed answer:** It includes retrieval, history compression, tool results, memory, instructions and examples, all under a token budget. I log the final request, label each block with its source, and remove content that does not change the result. I test by ablation: leave out a block and measure the effect.

**Be ready for:** How do you handle conflicting sources? Where do you place the question in a long prompt? How do you treat old conversation turns?

## 5. How do you defend an LLM application against prompt injection?

**Short answer (what must be in the first 30 seconds):** Assume it can succeed. Limit privileges, separate untrusted content from actions, validate outputs, require approval for risky steps, and monitor.

**Detailed answer:** Direct injection comes from users; indirect injection comes from content the model reads. Delimiters, instructions and classifiers reduce the rate but are not a boundary. Strong measures are architectural: no dangerous tools in the same context as untrusted text, allow-lists for destinations, removal of automatic link or image loading that can leak data, and policy checks in code. I keep an attack set in the test suite.

**Be ready for:** What is the risk of rendering Markdown images? How does a dual-model design help? How do you measure progress?

## 6. How do you test something that gives different answers each time?

**Short answer (what must be in the first 30 seconds):** Assert properties instead of exact text, run cases several times, report pass rates, and combine code checks with calibrated judges and human review.

**Detailed answer:** Deterministic parts get ordinary unit tests with a fake model. Model behaviour gets an evaluation set with checks for structure, required facts, forbidden content and rubric scores. Thresholds are set on rates, for example 95% of critical cases in three runs. CI runs a fast subset on every prompt change and the full set at night.

**Be ready for:** How do you avoid flaky pipelines? When can a model judge be trusted? How large is the set?

## 7. Design the client layer between your application and several model providers.

**Short answer (what must be in the first 30 seconds):** One internal interface with typed requests and results, and adapters per provider. Add deadlines, retries, rate limits, circuit breaking, fallbacks, caching, usage accounting and tracing.

**Detailed answer:** The interface should cover common needs without hiding useful differences, such as caching or reasoning settings, so I allow provider options explicitly. Prompts may need variants per model. Fallback chains are evaluated and exercised. Usage is recorded by tenant, feature and version. An existing gateway library can provide much of this, but the contract remains ours.

**Be ready for:** Where do you put rate limits? How do you handle streaming in the interface? Build or adopt?

## 8. Explain the caching layers available for LLM applications.

**Short answer (what must be in the first 30 seconds):** Exact response cache, provider prefix cache, semantic cache, retrieval and embedding caches. They differ in safety, hit rate and savings.

**Detailed answer:** Prefix caching is safe, because the model still generates a fresh answer, and it rewards stable prompt beginnings. Exact response caching suits repeated identical requests and needs a complete key, including permission scope. Semantic caching has the highest risk of wrong or leaked answers. Embedding and retrieval caches are ordinary data caches with invalidation on document or model change.

**Be ready for:** How do you invalidate after a document update? How do you prevent leakage between tenants? What hit rate makes it worthwhile?

## 9. When do you use one call, a chain, or an agent?

**Short answer (what must be in the first 30 seconds):** One call if the context is known and the task is simple; a chain if steps are known in advance; an agent only if the steps depend on what is discovered.

**Detailed answer:** Each level adds latency, cost and failure modes. Chains allow validation between steps and different models per step. Agents need limits, observability and evaluation of trajectories. I start with the simplest and move up when the evaluation shows a class of cases that it cannot solve.

**Be ready for:** How do you validate between steps? What is the failure rate of a five-step chain at 95% per step? How do you go back from an agent to a chain?

## 10. How do you reduce the cost of an LLM feature without hurting quality?

**Short answer (what must be in the first 30 seconds):** Measure cost per successful task, then cut unnecessary context, shorten outputs, cache stable prefixes, route easy cases to smaller models and batch offline work, checking the evaluation each time.

**Detailed answer:** Usually a few features or tenants cause most of the spending. Input often dominates because history, tool definitions and retrieved text are repeated. Output length is the next lever. Retries and agent loops multiply cost silently. Each measure is evaluated because a cheaper wrong answer creates support cost.

**Be ready for:** Which metric do you show finance? When is batching possible? What limits do you set per tenant?
