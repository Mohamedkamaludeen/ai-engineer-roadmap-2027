# Validation answers — Module 07: Generative AI and LLM Fundamentals

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. From text to assistant

### What generative AI is

1. *Explain:* What is a foundation model, and what changes for engineers?

   **Expected:** A model pretrained on broad data that can be adapted to many tasks. Work moves from training a model per task to building context, tools, evaluation and controls around a general one.

2. *Apply:* Give one task where a generative model is unnecessary.

   **Expected:** Any fixed-label decision on structured data, such as predicting late payment from account fields.

### Training stages

1. *Explain:* What would a purely pretrained model do with the input "What is the capital of France?"

   **Expected:** It continues the text. It might answer, but it might also produce more quiz questions. Instruction tuning teaches it to treat the text as a request.

2. *Do:* Compare a base and an instruction-tuned version of the same small open model with three prompts.

   **Expected:** The base model continues the pattern while the tuned model answers in the requested format.

### Inference and next-token prediction

1. *Explain:* Why is generating 500 tokens slower than reading 5,000?

   **Expected:** The prompt is processed in parallel during prefill, while output tokens are created one after another, each needing a forward pass.

2. *Do:* Measure time to first token and tokens per second for a short and a long prompt.

   **Expected:** A longer prompt mainly raises the time to first token; a longer output raises the total time linearly.

## 2. Controlling generation

### Sampling

1. *Explain:* Does temperature 0 guarantee identical outputs?

   **Expected:** No. It selects the most likely token, but batching, floating-point order, hardware and model updates can still change results. Design for small differences.

2. *Do:* With probabilities [0.5, 0.3, 0.15, 0.05], which tokens survive top-k = 3 and top-p = 0.8?

   **Expected:** Top-k keeps the first three. Top-p keeps the smallest set reaching 0.8, which is the first two.

3. *Apply:* Choose settings for JSON extraction and for brainstorming names.

   **Expected:** Low temperature with schema-constrained output for extraction. Higher temperature with several samples and de-duplication for brainstorming.

### Tokens and context windows

1. *Explain:* A model has a 1-million-token window. Why not send the whole knowledge base in each request?

   **Expected:** Cost and latency grow with each token, accuracy drops when relevant facts are buried, access control per document is lost, and citations become harder to verify.

2. *Do:* Write a function that keeps the system prompt and as many recent turns as fit in N tokens.

   **Expected:** It always reserves room for the output, drops the oldest complete turns first and never splits a tool call from its result.

## 3. Embeddings and semantic similarity

### Vector representations

1. *Explain:* Can you compare embeddings from two different models?

   **Expected:** No. Each model defines its own space. Changing the embedding model means re-embedding the whole collection.

2. *Do:* Embed five sentences including a paraphrase and a negation, and print the similarity matrix.

   **Expected:** The paraphrase scores high. The negated sentence usually also scores high, which shows the limit.

## 4. Limitations

### Hallucinations

1. *Explain:* Why do language models hallucinate?

   **Expected:** They are trained to produce likely text, not verified statements. When knowledge is missing or the prompt presupposes something false, the likely continuation is still a fluent answer, and training often rewards guessing over abstaining.

2. *Do:* Ask a model about an invented product feature, with and without an instruction to rely only on provided text.

   **Expected:** Without grounding it often invents details. With a source and permission to decline, it usually says the information is not available.

### Capabilities and limits

1. *Explain:* A model leads a public benchmark. Why might it be worse for you?

   **Expected:** The benchmark may not resemble your inputs, may be contaminated by training data, ignores your latency, cost and language needs, and averages hide failures on your key cases.

2. *Do:* Write ten test cases for a task you know, with pass criteria, and run two models.

   **Expected:** You have a small table of pass rates and at least one surprising failure.

## 5. Choosing and hosting models

### Model selection

1. *Explain:* What is the difference between "open weights" and "open source" for models?

   **Expected:** Open weights means that you can download and run the parameters under a licence. Open source in the full sense also covers training data information and code, and permissive use rights. Many popular models are open weights only.

2. *Do:* Write a decision record comparing three models for one feature.

   **Expected:** It states requirements, evaluation results, cost per request, latency, licence, risks, the decision and a review date.

### Hosting and sizing

1. *Explain:* What does quantisation trade?

   **Expected:** Lower precision reduces memory and often increases speed, at the cost of some accuracy that varies by model, bit width and task. Evaluate it on your own cases.

2. *Do:* Will a 13-billion-parameter model fit on a 12 GB GPU at 16-bit, 8-bit or 4-bit?

   **Expected:** Weights need about 26, 13 and 6.5 GB. Only 4-bit leaves room for cache and overhead.

### Latency, throughput and cost

1. *Explain:* Why is cost per successful task better than cost per request?

   **Expected:** A cheap model that needs three attempts or human correction may cost more per useful result than an expensive one that succeeds at once.

2. *Do:* Calculate the cost of 100,000 requests with 2,000 input and 300 output tokens at prices of 1.00 and 4.00 per million tokens.

   **Expected:** Input 200 M tokens = 200; output 30 M tokens = 120; total 320.
