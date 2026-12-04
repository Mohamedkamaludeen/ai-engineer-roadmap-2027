# Module 17 — Advanced AI Engineering

Extend your range to images, documents, speech, video, graphs, small and on-device models, and systems that reason for longer. Most topics here are specialisations: choose what your work needs.

**Stage:** Production AI Engineer · **Milestone:** You can judge when an advanced technique is worth its complexity and have built at least one multimodal or efficiency project to prove it.

## Learning objectives

- Build document-intelligence pipelines with OCR, layout and structured extraction
- Use vision-language, speech and video models with measurable quality
- Extend retrieval to multimodal content and knowledge graphs where they beat simpler search
- Select and deploy small, compressed or on-device models
- Understand distributed inference and modern serving techniques at a decision level
- Work with reasoning models and long-context systems, and follow new architectures critically

## Prerequisites

- Modules 06 to 09 and 13
- Module 05 for the compression and vision topics

## What changes for a software engineer

**You can reuse:**

- Media processing pipelines, queues and storage design carry over directly
- Mobile and edge experience helps with on-device AI: size, battery, updates and offline behaviour

**You need to extend:**

- Evaluation changes with modality: word error rate, field accuracy and localisation replace text metrics
- Data volumes and privacy demands grow with audio, images and video

## How deep to go

- Core for every AI Engineer: document intelligence, structured extraction and vision-language basics
- Important for many roles: speech, small language models and reasoning models
- Advanced and Optional topics never block module completion; pick them when a project needs them

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Document intelligence

*Companies run on documents. This is the most frequently requested multimodal skill.*

#### OCR and layout `Core`

- [ ] OCR
- [ ] Text detection and recognition
- [ ] Image quality and preprocessing
- [ ] Layout analysis
- [ ] Reading order
- [ ] Tables
- [ ] Handwriting
- [ ] Forms and key-value pairs
- [ ] Digital PDFs do not need OCR
- [ ] Vision models vs OCR engines
- [ ] Character and word error rates
- [ ] Cloud document services
- [ ] Human review for low quality

**Validate yourself:**

1. *Explain:* When do you prefer a classic OCR engine to a vision-language model?
2. *Do:* Compute the character error rate between "1nvoice" and "invoice".

#### Structured extraction `Core`

- [ ] Document intelligence pipelines
- [ ] Document classification and splitting
- [ ] Structured extraction with schemas
- [ ] Evidence with page and position
- [ ] Cross-field validation
- [ ] Confidence from checks, not from the model
- [ ] Multi-page documents
- [ ] Exceptions queue
- [ ] Field-level evaluation
- [ ] Straight-through processing rate

**Validate yourself:**

1. *Explain:* What is the straight-through processing rate, and why must it be read together with accuracy?
2. *Do:* Define automatic checks for an invoice.

### 2. Vision

*Understanding images is now an API call. Knowing its limits is the engineering part.*

#### Computer vision and vision-language models `Core`

- [ ] Multimodal AI
- [ ] Image understanding
- [ ] Computer vision tasks: classification, detection, segmentation
- [ ] Vision-language models
- [ ] Images as tokens, resolution and cost
- [ ] Prompting with images
- [ ] Grounding and coordinates
- [ ] Weaknesses: counting, small text, spatial relations
- [ ] Charts and screenshots
- [ ] Hallucinated details
- [ ] Privacy of faces and locations
- [ ] Classic detector vs general model
- [ ] Image embeddings and CLIP-style models `Important`

**Validate yourself:**

1. *Explain:* Why might a vision-language model misread a small number in a large screenshot?
2. *Do:* Test a vision-language model with 20 photos on counting objects and reading labels.

#### Image generation `Optional`

- [ ] Diffusion models
- [ ] Text-to-image control
- [ ] Editing and inpainting
- [ ] Adapters for styles
- [ ] Evaluation of images
- [ ] Rights, consent and labelling
- [ ] Safety filters

**Validate yourself:**

1. *Explain:* What does a diffusion model learn?
2. *Do:* Create four variants of a product image and evaluate them with a written rubric.

### 3. Speech and video

*Voice interfaces are latency problems with a language model in the middle.*

#### Speech recognition and generation `Important`

- [ ] Speech recognition
- [ ] Audio processing: sampling rate, channels, noise
- [ ] Voice activity detection
- [ ] Word error rate
- [ ] Accents, domain terms and code-switching
- [ ] Speaker diarisation
- [ ] Timestamps
- [ ] Speech generation
- [ ] Voice cloning and consent
- [ ] Streaming recognition
- [ ] Voice agents: latency budget and interruptions
- [ ] Speech-to-speech models `Advanced`

**Validate yourself:**

1. *Explain:* Which parts make up the delay in a voice assistant?
2. *Do:* Compute the word error rate for the reference "book a table for two" and the output "book table for too".

#### Video understanding `Advanced`

- [ ] Video understanding
- [ ] Frame sampling
- [ ] Combining transcript and images
- [ ] Events and timestamps
- [ ] Long videos and cost
- [ ] Search in video archives
- [ ] Privacy and surveillance limits

**Validate yourself:**

1. *Explain:* Why is sampling one frame per second sometimes insufficient?
2. *Do:* Build a searchable index for a 10-minute video from transcript segments and key frames.

### 4. Advanced retrieval and knowledge

*Use these when you have shown that good hybrid search is not enough.*

#### Multimodal RAG `Important`

- [ ] Multimodal RAG
- [ ] Text descriptions of images
- [ ] Joint text-image embeddings
- [ ] Page images with visual retrieval
- [ ] Tables and charts as data
- [ ] Citing images and pages
- [ ] Evaluation with visual questions
- [ ] Cost control

**Validate yourself:**

1. *Explain:* Compare two ways to make diagrams searchable.
2. *Do:* Ask ten questions that can be answered only from figures and compare both methods.

#### Graph RAG and knowledge graphs `Advanced`

- [ ] Knowledge graphs
- [ ] Entities, relations and schema
- [ ] Extraction with LLMs
- [ ] Entity resolution
- [ ] Graph RAG
- [ ] Community summaries
- [ ] Multi-hop questions
- [ ] Graph databases and queries
- [ ] Maintenance cost
- [ ] When graphs beat vectors
- [ ] Combining graph, vector and SQL

**Validate yourself:**

1. *Explain:* Which questions justify a knowledge graph?
2. *Do:* Extract entities and relations from ten documents and answer one two-hop question with a query.

#### Long-context and advanced retrieval systems `Important`

- [ ] Long-context systems
- [ ] Measuring recall by position
- [ ] Context caching for large documents
- [ ] Retrieval with long passages
- [ ] Late interaction models `Advanced`
- [ ] Learned sparse retrieval `Advanced`
- [ ] Query planning `Advanced`
- [ ] Memory architectures `Advanced`

**Validate yourself:**

1. *Explain:* How do you test whether a model really uses its long context?
2. *Do:* Run a small position test at three lengths.

### 5. Efficient and local models

*The best model is often the smallest one that passes your evaluation.*

#### Small language models `Important`

- [ ] Small language models
- [ ] Where they are sufficient
- [ ] Task-specific tuning
- [ ] Routing between small and large
- [ ] Cost and latency comparison
- [ ] Structured output with small models
- [ ] Multilingual limits
- [ ] Maintenance

**Validate yourself:**

1. *Explain:* Which tasks suit a small language model well?
2. *Do:* Replace a large model in one task with a small one and measure the quality difference.

#### On-device and edge AI `Advanced`

- [ ] On-device AI
- [ ] Edge inference
- [ ] Reasons: privacy, offline use, latency and cost
- [ ] Memory, battery and heat
- [ ] Formats and runtimes: ONNX, Core ML, LiteRT, llama.cpp
- [ ] Browser inference with WebGPU
- [ ] NPUs
- [ ] Model updates and versions on devices
- [ ] Hybrid local and cloud
- [ ] Protection of models on devices

**Validate yourself:**

1. *Explain:* What makes updates harder for on-device models?
2. *Do:* Run a quantised model on a laptop or phone and record memory, tokens per second and temperature behaviour.

#### Model compression and distributed inference `Advanced`

- [ ] Model compression
- [ ] Quantisation in depth
- [ ] Pruning
- [ ] Distillation
- [ ] Distributed inference
- [ ] Tensor and pipeline parallelism
- [ ] Speculative decoding
- [ ] Prefill and decode separation
- [ ] Mixture-of-experts serving
- [ ] Interconnect as bottleneck
- [ ] Choosing hardware

**Validate yourself:**

1. *Explain:* How does speculative decoding speed up generation without changing the result?
2. *Do:* Calculate the expected accepted tokens per check for 4 drafts with 70% acceptance each.

### 6. Reasoning and new architectures

*Follow the field with an evaluation set, not with headlines.*

#### Reasoning models `Important`

- [ ] Reasoning models
- [ ] Test-time compute
- [ ] Thinking budgets
- [ ] Suitable tasks
- [ ] Prompting differences
- [ ] Verifiers and reward signals
- [ ] Cost and latency control
- [ ] Limits of visible reasoning
- [ ] Combination with tools
- [ ] Routing to reasoning

**Validate yourself:**

1. *Explain:* What does "test-time compute" mean?
2. *Do:* Compare three reasoning levels on 20 of your difficult cases.

#### Emerging architectures `Optional`

- [ ] Emerging AI architectures
- [ ] State-space and hybrid models
- [ ] Diffusion language models
- [ ] Mixture-of-experts trends
- [ ] World models
- [ ] Continual learning
- [ ] Robotics and embodied AI
- [ ] Reading a paper efficiently
- [ ] Reproducing a claim
- [ ] Deciding what to ignore

**Validate yourself:**

1. *Explain:* Which questions do you ask about a new architecture claim?
2. *Do:* Write a half-page summary of one new technique with a decision: adopt, observe or ignore.

## Practical exercises

- Extract structured data from 20 varied invoices or forms and report accuracy per field
- Compare a vision-language model with OCR plus a text model on tables, handwriting and poor scans
- Transcribe ten minutes of your own audio, calculate the word error rate and list the typical errors
- Run a small model on your laptop or phone and describe what it can and cannot replace

## Assessments

- Multiple choice (17 questions): `assessments/mcq/17-advanced-ai.md`
- Interview questions (10): `assessments/interview/17-advanced-ai.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/17-advanced-ai.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/17-advanced-ai.md`

## Completion criteria

- [ ] All 77 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 16 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can judge when an advanced technique is worth its complexity and have built at least one multimodal or efficiency project to prove it.
