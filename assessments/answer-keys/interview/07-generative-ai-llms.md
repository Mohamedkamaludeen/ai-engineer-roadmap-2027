# Interview answers — Module 07: Generative AI and LLM Fundamentals

## 1. Explain how an LLM is created, from raw data to a chat assistant.

**Short answer (what must be in the first 30 seconds):** Pretraining on large text with next-token prediction, then instruction tuning, then preference or reinforcement training, with evaluation and safety work throughout.

**Detailed answer:** Pretraining gives broad language ability and knowledge up to a cut-off date. Supervised instruction data teaches the conversational format and task following. Preference optimisation, through RLHF or direct methods, makes answers more helpful and safer. Reasoning models add reinforcement learning on tasks with checkable answers. Each stage can introduce side effects such as sycophancy or excessive refusals.

**Be ready for:** What is a base model good for? What does alignment not guarantee? Where does distillation fit?

## 2. Why do LLMs hallucinate, and what do you do about it?

**Short answer (what must be in the first 30 seconds):** They optimise for plausible text, not verified truth. Use grounding, the option to abstain, verification, and design the interface for uncertainty.

**Detailed answer:** Missing knowledge, ambiguous questions and false premises produce fluent guesses. Retrieval supplies evidence, but the model may still add unsupported claims, so require citations and verify them in code or with a separate check. Measure the rate on an evaluation set that includes unanswerable questions. For high-stakes facts, let code or a database produce the value and let the model only phrase it.

**Be ready for:** How do you measure hallucination? Does a lower temperature solve it? When is it acceptable?

## 3. Explain temperature, top-k and top-p, and how you would set them.

**Short answer (what must be in the first 30 seconds):** Temperature rescales logits, top-k limits candidates to the k best, and top-p to the smallest set with the given probability mass. Use low randomness for extraction, more for creative variety.

**Detailed answer:** Usually tune one of temperature and top-p, not both, because effects interact. Settings are part of the released configuration and need regression tests. Some reasoning models fix or ignore these parameters. If variety is needed, generating several candidates and selecting with a check is more reliable than a high temperature alone.

**Be ready for:** Why is temperature 0 not fully deterministic? What is greedy decoding's weakness? When is beam search used?

## 4. How do you choose a model for a new feature?

**Short answer (what must be in the first 30 seconds):** Write requirements, build an evaluation set, shortlist by constraints, compare quality, latency and cost per successful task, and record the decision with a review date.

**Detailed answer:** Hard constraints such as data location, licence, language and modality come first, because they remove candidates quickly. I start with the smallest plausible model and move up only if the evaluation shows a need. I check stability over repeated runs and behaviour on adversarial cases. The design keeps the model behind an interface so it can be replaced, and the evaluation set makes the replacement safe.

**Be ready for:** How large is the first evaluation set? How do you handle deprecation? When do you route between models?

## 5. Estimate the infrastructure for serving an 8B model to 50 concurrent users.

**Short answer (what must be in the first 30 seconds):** Weights at 16-bit need about 16 GB; add the KV cache per active sequence, then check throughput against the required tokens per second.

**Detailed answer:** Assume 32 layers, 8 KV heads with dimension 128: about 131 KB per token at 16-bit, so 4,000 tokens need roughly 0.5 GB per sequence, and 50 sequences need about 26 GB. Together with the weights this suggests a 48 GB card or two smaller ones, or quantised weights and a shorter context. Then load-test with continuous batching for time to first token and tokens per second. Concurrent users are not concurrent requests, because people read and type.

**Be ready for:** What does continuous batching change? What is the effect of longer prompts? Where do you add a queue?

## 6. A model offers a one-million-token context. Is RAG obsolete?

**Short answer (what must be in the first 30 seconds):** No. Cost, latency, accuracy with irrelevant text, access control, freshness and citations still favour retrieving the relevant parts.

**Detailed answer:** Long context is excellent for a few large documents analysed as a whole. For a big or changing corpus, sending everything each time is wasteful, and quality can fall when the key facts are buried. Both work together: retrieve generously, then let the model read longer passages. Prompt caching lowers the cost of repeated long prefixes but not the attention problem.

**Be ready for:** What is "lost in the middle"? How would you test it for your model? When would you skip retrieval?

## 7. What are embeddings, and how do they differ from what a chat model returns?

**Short answer (what must be in the first 30 seconds):** Fixed-length vectors that place similar texts close together. A chat model returns generated text.

**Detailed answer:** Embedding models are trained so that distance reflects semantic relatedness. They are cheap, fast and deterministic enough to store and index. Typical uses are search, clustering, deduplication, classification and recommendation. They are weak with negation, exact identifiers and numbers, and they are tied to the model version that produced them.

**Be ready for:** How do you choose dimensions? What happens when the model changes? How do you set a similarity threshold?

## 8. What is quantisation, and how do you decide whether to use it?

**Short answer (what must be in the first 30 seconds):** Store weights, and sometimes activations, with fewer bits to save memory and increase speed. Decide from measured quality on your own tasks.

**Detailed answer:** Eight-bit usually has a negligible effect, and four-bit is often acceptable but can hurt reasoning, long context or less common languages. Methods differ: post-training approaches calibrate on samples, while others are made for fine-tuning. Compare the quantised large model with a smaller model at full precision using the same memory, since this is the real alternative.

**Be ready for:** Which parts are usually not quantised? Does it always increase speed? How does it relate to QLoRA?

## 9. When would you use a reasoning model, and what are the risks?

**Short answer (what must be in the first 30 seconds):** For multi-step problems with checkable results, such as code, planning and analysis. Risks are latency, cost, over-thinking and false trust in the shown reasoning.

**Detailed answer:** Compare it with a standard model plus good context on your evaluation set. Set a budget for thinking and a timeout. Use it selectively: a router can send only hard cases. Do not show the reasoning as an audit trail, because it may not be a faithful explanation, and do not parse it in code.

**Be ready for:** How do you detect a hard case? What do you show users while they wait? How do you evaluate the benefit?

## 10. Explain latency and throughput for LLM serving to a product manager.

**Short answer (what must be in the first 30 seconds):** Latency is how long one user waits. Throughput is how much work the system completes per second. Larger batches raise throughput and can increase waiting.

**Detailed answer:** Users feel the time to first token and the speed at which the text streams. The company pays for GPUs, which are used efficiently only when many requests share them. The design target is a balance, for example p95 time to first token under one second at the expected peak, with the cheapest setup that meets it.

**Be ready for:** Why does streaming help? Which metric matters for a nightly batch job? How does prompt length influence each?
