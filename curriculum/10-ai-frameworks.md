# Module 10 — AI Frameworks and Ecosystem

Know what problem each major tool solves, what it costs you, and how to leave it. Build with thin layers and adopt frameworks deliberately rather than by default.

**Stage:** AI Application Engineer · **Milestone:** For any AI tool you can state the problem it solves, the code it replaces, the risk it adds and a credible alternative.

## Learning objectives

- Map the AI tool landscape by layer instead of memorising names
- Use Hugging Face Transformers, Datasets and Tokenizers with awareness of what they do underneath
- Decide when LangChain, LangGraph, LlamaIndex or Semantic Kernel is worth its abstraction
- Call hosted models from several providers through native and OpenAI-compatible APIs
- Serve open models with Ollama for development and vLLM for production
- Build typed services with FastAPI and Pydantic around model calls
- Compare cloud AI platforms by capability, governance and lock-in

## Prerequisites

- Modules 08 and 09: structured output, tool calling, retrieval and evaluation
- Module 01: FastAPI, Pydantic and async Python

## What changes for a software engineer

**You can reuse:**

- Evaluate AI frameworks like any dependency: API stability, release cadence, security, exit cost
- The adapter pattern and contract tests keep vendors replaceable

**You need to extend:**

- Frameworks in this field change quickly; pin versions and isolate them behind your own interfaces
- Hidden prompts inside frameworks are part of your system's behaviour

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. The landscape by layer

*Names change every year. Layers and problems do not.*

#### Mapping the ecosystem `Core`

- [ ] Layers: model, serving, access, orchestration, data, evaluation, observability
- [ ] Libraries vs frameworks vs platforms
- [ ] Build, adopt or buy
- [ ] Reading a project's health: releases, issues, governance
- [ ] Licences
- [ ] Version pinning and upgrade policy
- [ ] Isolating a dependency behind an interface
- [ ] Cost of abstraction: debugging and latency
- [ ] Security of a young ecosystem

**Validate yourself:**

1. *Explain:* What is the first question to ask about an AI framework?
2. *Do:* Place ten tools you have heard of into layers.

### 2. Hugging Face libraries

*The common toolbox for open models, from tokeniser to training.*

#### Transformers, Datasets and Tokenizers `Core`

- [ ] Hugging Face Transformers: unified model classes
- [ ] Configuration, weights and tokeniser files
- [ ] Generation API and generation config
- [ ] Chat templates
- [ ] Hugging Face Datasets: memory-mapped Arrow tables
- [ ] Map, filter and streaming
- [ ] Hugging Face Tokenizers: fast tokenisers and training your own
- [ ] Offsets and alignment `Important`
- [ ] Accelerate for device placement `Important`
- [ ] PEFT and TRL (see Module 12)
- [ ] Evaluate and leaderboards `Optional`
- [ ] When Transformers is not the right serving tool

**Validate yourself:**

1. *Explain:* Why can a dataset larger than memory be processed with the Datasets library?
2. *Do:* Apply a chat template to three messages and print the raw string.

### 3. Orchestration frameworks

*Useful when they remove real work. Harmful when they hide the prompt you need to debug.*

#### LangChain and LangGraph `Core`

- [ ] LangChain: components and integrations
- [ ] Runnables and composition
- [ ] Document loaders and splitters
- [ ] Output parsers
- [ ] Where LangChain helps and where it hides
- [ ] LangGraph: explicit state graphs
- [ ] Nodes, edges and conditional routing
- [ ] Typed state and reducers
- [ ] Checkpointing and resuming
- [ ] Interrupts for human approval
- [ ] Streaming events
- [ ] Subgraphs `Important`
- [ ] When plain functions are enough

**Validate yourself:**

1. *Explain:* Which problem does LangGraph solve that a Python loop does not?
2. *Do:* Build a two-node graph with a conditional edge and a checkpoint, stop it, then resume it.

#### LlamaIndex and Semantic Kernel `Important`

- [ ] LlamaIndex: data connectors and indexes
- [ ] Nodes, retrievers and query engines
- [ ] Strength in document-heavy applications
- [ ] Semantic Kernel: plugins and planners
- [ ] Fit with .NET, Java and enterprise Microsoft stacks
- [ ] Microsoft Agent Framework as a successor direction
- [ ] Haystack, DSPy and Pydantic AI (awareness) `Optional`
- [ ] Comparing the same task across frameworks

**Validate yourself:**

1. *Explain:* When would you recommend Semantic Kernel?
2. *Apply:* A team wants question answering over 30 file types from five sources. Which framework strength is relevant?

### 4. Model access

*Treat model providers as interchangeable where possible and different where it matters.*

#### Model APIs `Core`

- [ ] Model APIs: messages, content blocks, tools and usage
- [ ] OpenAI-compatible APIs as a de facto interface
- [ ] What compatibility does not guarantee
- [ ] Responses-style stateful APIs vs stateless messages `Important`
- [ ] Anthropic APIs: Messages API, system prompt, tool use blocks and prompt caching
- [ ] Multimodal inputs
- [ ] Structured output differences
- [ ] Streaming event formats
- [ ] Error and rate-limit semantics
- [ ] Batch endpoints
- [ ] Key management and rotation
- [ ] Data retention settings

**Validate yourself:**

1. *Explain:* Two servers are "OpenAI-compatible". What can still differ?
2. *Do:* Call two different providers through your own interface and normalise text, tool calls, stop reason and usage.

#### Gateways and routing `Important`

- [ ] LiteLLM: one interface to many providers
- [ ] Library mode vs proxy mode
- [ ] Virtual keys and budgets
- [ ] Central logging
- [ ] Fallback and load balancing
- [ ] Gateway as a single point of failure
- [ ] Commercial and cloud gateways
- [ ] Policy enforcement in one place

**Validate yourself:**

1. *Explain:* What does a gateway add compared with calling providers directly?
2. *Do:* Configure a fallback between two models in a gateway or your own router and simulate an outage.

### 5. Running open models

*Local tools make development cheap; serving engines make production efficient.*

#### Ollama and vLLM `Core`

- [ ] Ollama: local models with one command
- [ ] Model files and quantised variants
- [ ] Local API
- [ ] Limits of Ollama under concurrency
- [ ] vLLM: high-throughput serving
- [ ] Continuous batching
- [ ] Paged attention memory
- [ ] Prefix caching
- [ ] Tensor parallelism `Important`
- [ ] LoRA adapters at serving time `Important`
- [ ] Tool calling and structured output options
- [ ] llama.cpp and other engines (awareness) `Optional`
- [ ] Choosing hardware
- [ ] Health checks and warm-up

**Validate yourself:**

1. *Explain:* Why does vLLM serve many users better than a simple generate loop?
2. *Do:* Run a small model in Ollama and call it with the same client code as a hosted API.

### 6. Service frameworks

*The AI part is usually a small box inside an ordinary service. These libraries are the box's walls.*

#### FastAPI and Pydantic for AI services `Core`

- [ ] FastAPI: async endpoints for model calls
- [ ] Streaming responses
- [ ] Lifespan events to load models and clients
- [ ] Background tasks and their limits
- [ ] Pydantic: validation of requests and model output
- [ ] JSON Schema generation for tools
- [ ] Settings and secrets
- [ ] Dependency injection for clients and fakes
- [ ] Concurrency limits
- [ ] Authentication
- [ ] Problem responses
- [ ] Containerising the service

**Validate yourself:**

1. *Explain:* Why create the model client in a lifespan handler rather than in each request?
2. *Do:* Generate a tool's JSON Schema from a Pydantic model and use the same model to validate the arguments.

### 7. Cloud AI platforms

*You will often meet models inside a company's existing cloud contract. Learn the categories; details follow in Module 15.*

#### Azure, AWS and Google `Important`

- [ ] Azure AI Foundry (Microsoft Foundry): model catalogue, deployments, agents and evaluation
- [ ] Azure OpenAI deployments and quotas
- [ ] AWS AI services: Amazon Bedrock for models, SageMaker for training and hosting
- [ ] Bedrock features: knowledge bases, guardrails and agents
- [ ] Task APIs for speech, vision and documents
- [ ] Google AI ecosystem: Gemini API, Vertex AI and its model garden
- [ ] TPUs
- [ ] Comparing identity, region, pricing and quota models
- [ ] Lock-in at model, data and workflow level
- [ ] Portability strategy

**Validate yourself:**

1. *Explain:* What are the three levels of lock-in on a cloud AI platform?
2. *Do:* Create a comparison table of the three platforms for one use case.

#### Evaluation and observability tools `Important`

- [ ] MLflow, Langfuse, LangSmith, Phoenix and similar tools: the problem they solve
- [ ] OpenTelemetry conventions for generative AI
- [ ] Traces, spans and token usage
- [ ] Prompt management features
- [ ] Self-hosted vs managed
- [ ] Sensitive data in traces
- [ ] Choosing one and linking it with existing monitoring

**Validate yourself:**

1. *Explain:* Why prefer OpenTelemetry-based tracing?
2. *Do:* Trace one request with retrieval, model call and tool call, and show tokens and latency for each span.

## Practical exercises

- Implement one small RAG flow three ways: plain Python, LangChain or LlamaIndex, and a provider SDK; compare code, debuggability and latency
- Point the same client code at a hosted API, Ollama and vLLM by changing only configuration
- Read the exact prompts that a framework sends in one of its ready-made chains
- Write a one-page adoption record for one tool, including how you would remove it

## Assessments

- Multiple choice (19 questions): `assessments/mcq/10-ai-frameworks.md`
- Interview questions (10): `assessments/interview/10-ai-frameworks.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/10-ai-frameworks.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/10-ai-frameworks.md`

## Completion criteria

- [ ] All 102 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 20 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** For any AI tool you can state the problem it solves, the code it replaces, the risk it adds and a credible alternative.
