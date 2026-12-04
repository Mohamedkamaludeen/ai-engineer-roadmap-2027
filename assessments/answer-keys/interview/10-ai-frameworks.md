# Interview answers — Module 10: AI Frameworks and Ecosystem

## 1. How do you decide whether to use an AI framework or write it yourself?

**Short answer (what must be in the first 30 seconds):** Define the problem, estimate your own code, check stability and transparency, try it on one real flow, and keep it behind your own interface.

**Detailed answer:** A chain of two model calls needs no framework. Durable state, human interrupts or 40 connectors may justify one. I read the prompts that it sends, test how errors surface, look at release history and breaking changes, and calculate the effort to remove it. The decision is recorded with a review date.

**Be ready for:** What would make you remove it? How do you handle breaking changes? What do you never delegate to a framework?

## 2. Explain LangChain versus LangGraph.

**Short answer (what must be in the first 30 seconds):** LangChain offers components and integrations. LangGraph offers a runtime for stateful workflows and agents as explicit graphs.

**Detailed answer:** With LangGraph, nodes are functions that return updates to a typed state, and edges decide what comes next, including cycles. Checkpoints enable resuming, human approval and inspection of earlier states. You can use it without LangChain components. For a simple linear flow, ordinary functions with tracing are clearer than either.

**Be ready for:** What is a reducer? Where do you store checkpoints? How do you test a node?

## 3. What are the pitfalls of "OpenAI-compatible" endpoints?

**Short answer (what must be in the first 30 seconds):** The basic format matches, but tool calling, structured output, streaming details, usage counting, limits and errors can differ.

**Detailed answer:** I write contract tests for each endpoint: plain text, streaming, tool call, parallel tool calls, schema output, long context, stop reasons, usage numbers and error codes. The adapter normalises differences, and unsupported features fail at start-up instead of in a request. Quality is a separate evaluation, since the same format says nothing about the model.

**Be ready for:** How do you handle provider-specific features? What about token counting? Where do you keep model capabilities?

## 4. Compare Ollama, vLLM and a hosted API.

**Short answer (what must be in the first 30 seconds):** Ollama is for local use and small internal tools, vLLM for efficient production serving on your GPUs, and a hosted API for quality and elasticity without operations.

**Detailed answer:** Ollama runs quantised models with minimal set-up, but it is not designed for high concurrency. vLLM provides continuous batching, prefix caching and parallelism, and needs GPU operations. Hosted APIs give the strongest models and pay per use, with data-processing and rate-limit considerations. A typical path is API or Ollama in development and the API or vLLM in production, with the same client interface.

**Be ready for:** What metrics do you take for a comparison? When does privacy decide? How do you plan GPU capacity?

## 5. Why are FastAPI and Pydantic so common in AI services?

**Short answer (what must be in the first 30 seconds):** They fit async I/O, streaming and typed validation, and generate schemas that also serve as tool definitions.

**Detailed answer:** Model calls are long network operations, so async endpoints use resources well. Pydantic validates both the caller's request and the model's response, and produces JSON Schema for structured output and tools. Dependencies make it simple to inject a fake model in tests. For heavy or long jobs, the API should enqueue work and not run it in the request.

**Be ready for:** When do you use plain def endpoints? How do you stream? What replaces background tasks?

## 6. Your company uses Azure, but the best model for your task is on another platform. How do you proceed?

**Short answer (what must be in the first 30 seconds):** Prove the advantage on your evaluation, check data, legal and network constraints, calculate the total cost, and compare it with the in-platform option before adding a vendor.

**Detailed answer:** Being "best" must be shown on your data. The in-platform model brings existing identity, private networking, billing and contracts. A second vendor needs a data-processing agreement, key management, monitoring and an outage plan. If the gain is large, put it behind the gateway with a fallback in the main cloud, and limit the data classes that may go there.

**Be ready for:** Who must approve? What does the fallback look like? How do you keep this reversible?

## 7. What do you check when you load a model with Transformers for the first time?

**Short answer (what must be in the first 30 seconds):** Licence, revision, dtype and device, chat template, special tokens, generation config, and a reproduction of a documented example.

**Detailed answer:** Defaults can surprise: full precision needs twice the memory, a missing chat template degrades output, and the generation config may contain sampling settings. I avoid executing code from the repository and prefer safetensors. I compare a few outputs with the model card before building on it.

**Be ready for:** How do you pin everything? What is trust_remote_code? Why is Transformers not your serving engine?

## 8. Design an internal LLM gateway for 30 teams.

**Short answer (what must be in the first 30 seconds):** An authenticated proxy with per-team keys, budgets, model catalogue, routing and fallback, logging with redaction, and high availability.

**Detailed answer:** Teams request a capability, such as "fast text", or a pinned model. The gateway enforces quotas and allowed data classes, records usage for cost allocation and emits traces. It must scale horizontally, support streaming and add only a few milliseconds. Content logging is off by default or redacted, with short retention. A published service objective and a direct emergency path reduce the single-point-of-failure risk.

**Be ready for:** Build or adopt? How do you roll out a model deprecation? How do you stop one team from using the whole quota?

## 9. How do you observe an LLM application?

**Short answer (what must be in the first 30 seconds):** Trace each request with spans for retrieval, model and tools, record versions, tokens, cost, latency and outcome, and sample for quality evaluation.

**Detailed answer:** I use OpenTelemetry so that model spans join the existing traces. Attributes include model, prompt version, stop reason and token counts. Prompt content is sensitive, so it is redacted or stored separately with access control. Dashboards show percentiles, error and refusal rates, cost per feature and online quality scores, with links to example traces.

**Be ready for:** What do you alert on? How do you sample? How do you connect feedback to a trace?

## 10. How would you migrate away from a framework that no longer fits?

**Short answer (what must be in the first 30 seconds):** Put your own interface in front, capture behaviour with tests and recorded requests, replace one flow at a time, and compare quality and latency.

**Detailed answer:** First extract the prompts and settings that the framework sends, because they are the real specification. Then implement flows with direct SDK calls or another runtime behind the same interface, and run both in shadow mode. State formats, such as checkpoints and memory, need a conversion or must be allowed to expire. Remove the dependency at the end and delete unused wrappers.

**Be ready for:** How do you deal with running workflows? Which tests do you need first? How do you prevent this next time?
