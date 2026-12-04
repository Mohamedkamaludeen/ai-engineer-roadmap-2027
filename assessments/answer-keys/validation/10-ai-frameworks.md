# Validation answers — Module 10: AI Frameworks and Ecosystem

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. The landscape by layer

### Mapping the ecosystem

1. *Explain:* What is the first question to ask about an AI framework?

   **Expected:** Which concrete problem in my system does it solve, and how many lines of my own code would solve the same problem?

2. *Do:* Place ten tools you have heard of into layers.

   **Expected:** Each tool has one primary layer and one sentence about the problem it solves. Overlaps are visible.

## 2. Hugging Face libraries

### Transformers, Datasets and Tokenizers

1. *Explain:* Why can a dataset larger than memory be processed with the Datasets library?

   **Expected:** It stores data in Arrow files that are memory-mapped, so only the parts in use are loaded. Streaming mode avoids even the local copy.

2. *Do:* Apply a chat template to three messages and print the raw string.

   **Expected:** You see the role markers and special tokens the model was trained with. Writing them by hand is a common source of bugs.

## 3. Orchestration frameworks

### LangChain and LangGraph

1. *Explain:* Which problem does LangGraph solve that a Python loop does not?

   **Expected:** Durable, inspectable state between steps: checkpoints, resuming after failure or human approval, branching and streaming, for workflows that outlive one request.

2. *Do:* Build a two-node graph with a conditional edge and a checkpoint, stop it, then resume it.

   **Expected:** The second run continues from the saved state instead of starting again.

### LlamaIndex and Semantic Kernel

1. *Explain:* When would you recommend Semantic Kernel?

   **Expected:** When the team builds mainly in .NET or Java on Microsoft platforms and wants AI features inside existing services with supported integrations. Check its current roadmap against Microsoft's newer agent framework.

2. *Apply:* A team wants question answering over 30 file types from five sources. Which framework strength is relevant?

   **Expected:** Connectors and index abstractions, which are a focus of LlamaIndex. Verify the quality of extraction for your files before committing.

## 4. Model access

### Model APIs

1. *Explain:* Two servers are "OpenAI-compatible". What can still differ?

   **Expected:** Supported parameters, tool-calling reliability, structured output, token counting, streaming details, error codes and limits. Run your contract tests against each one.

2. *Do:* Call two different providers through your own interface and normalise text, tool calls, stop reason and usage.

   **Expected:** The same test suite passes for both adapters.

### Gateways and routing

1. *Explain:* What does a gateway add compared with calling providers directly?

   **Expected:** Central keys, budgets, logging, routing and policy, and one place to change models. It also adds a network hop and a critical component that must be highly available.

2. *Do:* Configure a fallback between two models in a gateway or your own router and simulate an outage.

   **Expected:** Requests succeed through the second model and the event is visible in logs.

## 5. Running open models

### Ollama and vLLM

1. *Explain:* Why does vLLM serve many users better than a simple generate loop?

   **Expected:** Continuous batching adds and removes sequences at each step, and paged cache memory wastes little space, so the GPU stays busy with many requests of different length.

2. *Do:* Run a small model in Ollama and call it with the same client code as a hosted API.

   **Expected:** Only the base address, key and model name change.

## 6. Service frameworks

### FastAPI and Pydantic for AI services

1. *Explain:* Why create the model client in a lifespan handler rather than in each request?

   **Expected:** Connection pools and loaded weights are reused. Creating them per request adds latency and can exhaust sockets or memory.

2. *Do:* Generate a tool's JSON Schema from a Pydantic model and use the same model to validate the arguments.

   **Expected:** One definition serves both purposes, so schema and validation cannot drift apart.

## 7. Cloud AI platforms

### Azure, AWS and Google

1. *Explain:* What are the three levels of lock-in on a cloud AI platform?

   **Expected:** The model itself, the data and indexes stored in the platform, and the proprietary workflow or agent definitions. The last one is usually the hardest to move.

2. *Do:* Create a comparison table of the three platforms for one use case.

   **Expected:** The rows cover model choice, region, private networking, identity, evaluation, cost model and exit path.

### Evaluation and observability tools

1. *Explain:* Why prefer OpenTelemetry-based tracing?

   **Expected:** Model spans join the rest of the request trace, and the backend can be changed without rewriting the instrumentation.

2. *Do:* Trace one request with retrieval, model call and tool call, and show tokens and latency for each span.

   **Expected:** The trace identifies the slowest and the most expensive step.
