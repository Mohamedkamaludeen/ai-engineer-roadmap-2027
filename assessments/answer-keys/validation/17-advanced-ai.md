# Validation answers — Module 17: Advanced AI Engineering

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Document intelligence

### OCR and layout

1. *Explain:* When do you prefer a classic OCR engine to a vision-language model?

   **Expected:** For high volumes of clean printed text where cost, speed, coordinates and repeatability matter. Vision-language models help with complex layouts and interpretation, but can invent plausible text.

2. *Do:* Compute the character error rate between "1nvoice" and "invoice".

   **Expected:** One substitution of seven characters: 1/7 ≈ 14.3%.

### Structured extraction

1. *Explain:* What is the straight-through processing rate, and why must it be read together with accuracy?

   **Expected:** The share of documents processed without human work. It can be raised by accepting more errors, so report it at a fixed accuracy.

2. *Do:* Define automatic checks for an invoice.

   **Expected:** Sum of lines equals net total, tax calculation, date not in the future, known supplier, duplicate number, currency present.

## 2. Vision

### Computer vision and vision-language models

1. *Explain:* Why might a vision-language model misread a small number in a large screenshot?

   **Expected:** Images are scaled down or divided into tiles with limited tokens, so small details are lost. Crop the region or use a higher resolution setting.

2. *Do:* Test a vision-language model with 20 photos on counting objects and reading labels.

   **Expected:** Accuracy per task is reported, and unsuitable tasks go to a detector or OCR.

### Image generation

1. *Explain:* What does a diffusion model learn?

   **Expected:** To reverse a process that gradually adds noise. Starting from noise, it removes a little in each step, guided by the text.

2. *Do:* Create four variants of a product image and evaluate them with a written rubric.

   **Expected:** The rubric covers product accuracy, text errors, brand rules and legal questions.

## 3. Speech and video

### Speech recognition and generation

1. *Explain:* Which parts make up the delay in a voice assistant?

   **Expected:** Detecting the end of speech, recognition, the model's first tokens, the first synthesised audio, and network transport. Streaming overlaps these steps.

2. *Do:* Compute the word error rate for the reference "book a table for two" and the output "book table for too".

   **Expected:** One deletion and one substitution in five words: 40%.

### Video understanding

1. *Explain:* Why is sampling one frame per second sometimes insufficient?

   **Expected:** Short events and motion between frames are missed. The rate must fit the event that must be recognised.

2. *Do:* Build a searchable index for a 10-minute video from transcript segments and key frames.

   **Expected:** A question returns the matching timestamp and frame.

## 4. Advanced retrieval and knowledge

### Multimodal RAG

1. *Explain:* Compare two ways to make diagrams searchable.

   **Expected:** Generate text descriptions at ingestion (cheap search, possible errors or omissions) or embed the page image directly with a visual retrieval model (keeps the layout, needs more storage and a vision model for the answer).

2. *Do:* Ask ten questions that can be answered only from figures and compare both methods.

   **Expected:** A table shows recall and correctness per method and typical failures.

### Graph RAG and knowledge graphs

1. *Explain:* Which questions justify a knowledge graph?

   **Expected:** Questions about relations over several steps or about the whole collection, such as "which suppliers depend on the same sub-supplier?". Simple fact lookups do not.

2. *Do:* Extract entities and relations from ten documents and answer one two-hop question with a query.

   **Expected:** The answer lists the path through the graph with source references.

### Long-context and advanced retrieval systems

1. *Explain:* How do you test whether a model really uses its long context?

   **Expected:** Place known facts at different positions in realistic documents, ask questions that need one or several of them, and plot accuracy by position and length.

2. *Do:* Run a small position test at three lengths.

   **Expected:** The result shows at which length the quality falls for your task.

## 5. Efficient and local models

### Small language models

1. *Explain:* Which tasks suit a small language model well?

   **Expected:** Narrow and repeatable tasks: classification, extraction, rewriting, routing. They are weak at broad knowledge and long reasoning.

2. *Do:* Replace a large model in one task with a small one and measure the quality difference.

   **Expected:** The decision uses pass rate, latency and cost, with a fallback rule for uncertain cases.

### On-device and edge AI

1. *Explain:* What makes updates harder for on-device models?

   **Expected:** Many versions exist at the same time, downloads are large, devices differ in capability, and you cannot roll back quickly. Version compatibility and staged releases are needed.

2. *Do:* Run a quantised model on a laptop or phone and record memory, tokens per second and temperature behaviour.

   **Expected:** You can state for which feature and which devices it is usable.

### Model compression and distributed inference

1. *Explain:* How does speculative decoding speed up generation without changing the result?

   **Expected:** A small model proposes several tokens, and the large model checks them in one pass. Accepted tokens save steps; the acceptance rule preserves the large model's distribution.

2. *Do:* Calculate the expected accepted tokens per check for 4 drafts with 70% acceptance each.

   **Expected:** 0.7 + 0.49 + 0.343 + 0.24 ≈ 1.77 accepted drafts, plus one token from the large model.

## 6. Reasoning and new architectures

### Reasoning models

1. *Explain:* What does "test-time compute" mean?

   **Expected:** Spending more computation at answer time, through longer reasoning, several attempts or verification, to increase quality without changing the weights.

2. *Do:* Compare three reasoning levels on 20 of your difficult cases.

   **Expected:** A chart shows quality, cost and latency, and the level with the best trade-off is selected.

### Emerging architectures

1. *Explain:* Which questions do you ask about a new architecture claim?

   **Expected:** Compared with which baselines, on which tasks, at which cost, with which hardware, by whom, is code or a model available, and does it help my evaluation set?

2. *Do:* Write a half-page summary of one new technique with a decision: adopt, observe or ignore.

   **Expected:** The decision has a reason and a date for the next look.
