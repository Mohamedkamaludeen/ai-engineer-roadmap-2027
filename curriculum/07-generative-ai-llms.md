# Module 07 — Generative AI and LLM Fundamentals

Understand how large language models are built, how they generate text, why they fail, and how to choose, size and cost one for a real workload.

**Stage:** LLM Engineer · **Milestone:** You can choose a model with a written rationale, predict its cost, latency and memory, and explain its failure modes without mystique.

## Learning objectives

- Describe the path from pretraining to an aligned assistant and what each stage adds
- Explain decoding and choose sampling settings for a task
- Explain hallucination and other limitations mechanically, and select mitigations
- Use embeddings for similarity and know how they relate to generation
- Select between open and proprietary models using your own evaluation, licence and operating constraints
- Estimate memory, latency, throughput and cost, including quantisation and long context

## Prerequisites

- Module 06: tokenisation, attention, KV cache and decoder-only models
- Module 02: softmax, temperature and cross-entropy

## What changes for a software engineer

**You can reuse:**

- Capacity planning, latency budgets and unit economics are familiar; the units are now tokens
- Vendor selection, licensing and exit planning are the same discipline as for any dependency

**You need to extend:**

- The same input can produce different outputs, so contracts become distributions plus validation
- A model upgrade is a behavioural change without a changelog you can fully trust
- Model knowledge has a cut-off date and no built-in access to your data

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. From text to assistant

*Each training stage explains a behaviour you will see in production.*

#### What generative AI is `Core`

- [ ] What generative AI is
- [ ] Generative vs discriminative models
- [ ] Modalities: text, image, audio, video, code
- [ ] Foundation models
- [ ] LLM architecture in one page
- [ ] Scale: parameters, tokens and compute
- [ ] Emergent abilities and the debate `Optional`
- [ ] AI Engineer vs ML Engineer vs researcher roles

**Validate yourself:**

1. *Explain:* What is a foundation model, and what changes for engineers?
2. *Apply:* Give one task where a generative model is unnecessary.

#### Training stages `Core`

- [ ] Pretraining
- [ ] Training data and data quality
- [ ] Scaling laws (awareness) `Important`
- [ ] Fine-tuning
- [ ] Instruction tuning
- [ ] Alignment
- [ ] Human feedback and preference data
- [ ] RLHF and direct preference optimisation
- [ ] Reinforcement learning on verifiable tasks `Important`
- [ ] Reasoning models and hidden thinking tokens
- [ ] Knowledge cut-off
- [ ] Distillation
- [ ] Synthetic data `Important`

**Validate yourself:**

1. *Explain:* What would a purely pretrained model do with the input "What is the capital of France?"
2. *Do:* Compare a base and an instruction-tuned version of the same small open model with three prompts.

#### Inference and next-token prediction `Core`

- [ ] Inference
- [ ] Next-token prediction
- [ ] Autoregressive loop
- [ ] Logits and softmax
- [ ] Stop sequences and end tokens
- [ ] Maximum output length
- [ ] Prefill vs decode phases
- [ ] Time to first token
- [ ] Tokens per second
- [ ] Speculative decoding `Advanced`
- [ ] Why long outputs dominate latency

**Validate yourself:**

1. *Explain:* Why is generating 500 tokens slower than reading 5,000?
2. *Do:* Measure time to first token and tokens per second for a short and a long prompt.

### 2. Controlling generation

*Decoding settings are configuration with consequences. Treat them as part of the release.*

#### Sampling `Core`

- [ ] Sampling
- [ ] Greedy decoding
- [ ] Temperature
- [ ] Top-k
- [ ] Top-p (nucleus sampling)
- [ ] Interaction of settings
- [ ] Min-p `Optional`
- [ ] Frequency and presence penalties
- [ ] Beam search and where it fits `Important`
- [ ] Logit bias `Advanced`
- [ ] Seeds and reproducibility limits
- [ ] Parameters not supported by some reasoning models
- [ ] Constrained decoding with grammars or schemas `Important`

**Validate yourself:**

1. *Explain:* Does temperature 0 guarantee identical outputs?
2. *Do:* With probabilities [0.5, 0.3, 0.15, 0.05], which tokens survive top-k = 3 and top-p = 0.8?
3. *Apply:* Choose settings for JSON extraction and for brainstorming names.

#### Tokens and context windows `Core`

- [ ] Tokens
- [ ] Counting tokens before a call
- [ ] Context windows
- [ ] Input, output and reasoning token budgets
- [ ] Position effects in long context
- [ ] Context rot: quality falls as irrelevant text grows
- [ ] Context management
- [ ] Truncation strategies
- [ ] Summarising history
- [ ] Prompt caching of stable prefixes
- [ ] Why a large window does not replace retrieval

**Validate yourself:**

1. *Explain:* A model has a 1-million-token window. Why not send the whole knowledge base in each request?
2. *Do:* Write a function that keeps the system prompt and as many recent turns as fit in N tokens.

### 3. Embeddings and semantic similarity

*Embeddings are the second product of language models and the basis of search, clustering and memory.*

#### Vector representations `Core`

- [ ] Embeddings
- [ ] Vector representations of text
- [ ] Semantic similarity
- [ ] Embedding models vs generative models
- [ ] Dimensions and storage
- [ ] Similarity thresholds are model specific
- [ ] Clustering and deduplication
- [ ] Classification with embeddings
- [ ] Matryoshka (shortenable) embeddings `Important`
- [ ] Multilingual embeddings
- [ ] Limits: negation, numbers and exact codes

**Validate yourself:**

1. *Explain:* Can you compare embeddings from two different models?
2. *Do:* Embed five sentences including a paraphrase and a negation, and print the similarity matrix.

### 4. Limitations

*Reliable products are designed around known weaknesses, not around demos.*

#### Hallucinations `Core`

- [ ] Hallucinations
- [ ] Why models state false things fluently
- [ ] Intrinsic vs extrinsic hallucination
- [ ] Fabricated citations, names and APIs
- [ ] Grounding with sources
- [ ] Letting the model say it does not know
- [ ] Verification steps
- [ ] Confidence and calibration of statements
- [ ] Communicating uncertainty in the interface

**Validate yourself:**

1. *Explain:* Why do language models hallucinate?
2. *Do:* Ask a model about an invented product feature, with and without an instruction to rely only on provided text.

#### Capabilities and limits `Core`

- [ ] Model capabilities
- [ ] Model limitations
- [ ] Arithmetic and counting
- [ ] Multi-step reasoning
- [ ] Sensitivity to phrasing
- [ ] Sycophancy
- [ ] Outdated knowledge
- [ ] Bias from training data
- [ ] Non-determinism
- [ ] Instruction conflicts
- [ ] Memorisation and privacy
- [ ] Benchmarks: what they measure and contamination
- [ ] Building a private task benchmark

**Validate yourself:**

1. *Explain:* A model leads a public benchmark. Why might it be worse for you?
2. *Do:* Write ten test cases for a task you know, with pass criteria, and run two models.

### 5. Choosing and hosting models

*Model choice is an engineering decision with a review date, not a preference.*

#### Model selection `Core`

- [ ] Open-source vs proprietary models
- [ ] Open weights vs open source
- [ ] Licences and acceptable use
- [ ] Model selection criteria
- [ ] Quality on your evaluation set
- [ ] Language and modality support
- [ ] Data residency and retention terms
- [ ] Small model first, escalate when needed
- [ ] Reasoning model or standard model
- [ ] Version pinning and deprecation
- [ ] Exit plan and portability

**Validate yourself:**

1. *Explain:* What is the difference between "open weights" and "open source" for models?
2. *Do:* Write a decision record comparing three models for one feature.

#### Hosting and sizing `Core`

- [ ] Model hosting options: API, managed endpoint, self-hosted, on device
- [ ] Model sizes
- [ ] Memory for weights
- [ ] KV cache memory
- [ ] Quantization
- [ ] 8-bit and 4-bit formats
- [ ] GGUF, AWQ and GPTQ (awareness) `Important`
- [ ] Quality loss from quantisation
- [ ] CPU offloading
- [ ] Break-even between API and self-hosting
- [ ] Operational burden of self-hosting

**Validate yourself:**

1. *Explain:* What does quantisation trade?
2. *Do:* Will a 13-billion-parameter model fit on a 12 GB GPU at 16-bit, 8-bit or 4-bit?

#### Latency, throughput and cost `Core`

- [ ] Latency
- [ ] Throughput
- [ ] Batching trade-off
- [ ] Percentiles instead of averages
- [ ] Cost per request from token prices
- [ ] Input vs output price difference
- [ ] Cached input discounts
- [ ] Batch processing discounts
- [ ] Retry and tool-loop multipliers
- [ ] Cost per successful task
- [ ] Budgets and alerts
- [ ] Levers: shorter context, smaller model, caching

**Validate yourself:**

1. *Explain:* Why is cost per successful task better than cost per request?
2. *Do:* Calculate the cost of 100,000 requests with 2,000 input and 300 output tokens at prices of 1.00 and 4.00 per million tokens.

## Practical exercises

- Run one prompt 20 times at three temperatures and describe the differences with numbers
- Build a spreadsheet or script that estimates monthly cost from requests, input, output and cached tokens
- Run a small open model locally, full precision and quantised, and compare memory, speed and answers
- Write a one-page model selection record for a feature you know

## Assessments

- Multiple choice (18 questions): `assessments/mcq/07-generative-ai-llms.md`
- Interview questions (10): `assessments/interview/07-generative-ai-llms.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/07-generative-ai-llms.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/07-generative-ai-llms.md`

## Related projects

- Project 08 — Document Q&A with RAG: Company Handbook: `projects/08-rag-application/README.md`

## Completion criteria

- [ ] All 119 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 23 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can choose a model with a written rationale, predict its cost, latency and memory, and explain its failure modes without mystique.
