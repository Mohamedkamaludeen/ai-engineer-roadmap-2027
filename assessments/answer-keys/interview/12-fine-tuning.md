# Interview answers — Module 12: Fine-Tuning and Model Adaptation

## 1. RAG or fine-tuning: how do you decide?

**Short answer (what must be in the first 30 seconds):** RAG for facts that change, need sources or permissions. Fine-tuning for behaviour, format, style, or to make a small model good at a narrow task. They can be combined.

**Detailed answer:** First I check whether failures come from missing knowledge or from wrong behaviour, for example by putting the right facts in the prompt by hand. If the answer is then right, it is a retrieval problem. If it is still wrong in form or reasoning pattern, examples or fine-tuning may help. Cost, data volume and maintenance decide the rest.

**Be ready for:** Can fine-tuning reduce hallucination? How do they work together? What is the cheapest experiment?

## 2. Explain LoRA in detail.

**Short answer (what must be in the first 30 seconds):** Freeze the base weights and learn a low-rank update ΔW = B·A, scaled by alpha/r, for selected layers.

**Detailed answer:** A has shape (r, inputs) and B (outputs, r). B starts at zero, so training starts from the unchanged model. Only a fraction of a percent of the parameters is trained, which reduces gradient and optimiser memory. Rank controls capacity, target modules decide where the model can change, and merging adds the product into the weights for serving without overhead.

**Be ready for:** Why is B initialised with zero? What does alpha do? When is full fine-tuning better?

## 3. How do you build a good fine-tuning dataset?

**Short answer (what must be in the first 30 seconds):** Define the behaviour, write a guideline, collect diverse real cases with expert answers, review quality, remove duplicates and personal data, split by source, and document.

**Detailed answer:** I derive categories from real failures, not from imagination. Each category receives enough examples, including refusals and questions for clarification. Two reviewers label a sample independently, because disagreement shows that the guideline is unclear. Synthetic data extends coverage but is reviewed and must not dominate. The test set comes from real traffic and is never used for writing examples.

**Be ready for:** How many examples do you start with? What do you do with conflicting labels? How do you detect contamination?

## 4. Which hyperparameters matter most in LoRA training?

**Short answer (what must be in the first 30 seconds):** Learning rate, number of epochs and data quality matter most; then rank and target modules, batch size and schedule.

**Detailed answer:** A typical start is rank 8 to 16, learning rate around 1e-4 to 2e-4, 1 to 3 epochs, warm-up and cosine decay, and an effective batch of 8 to 32. I watch validation loss and sample outputs every few hundred steps. If both losses are high, I check the format first. If only validation is bad, I reduce epochs or add variety.

**Be ready for:** What is the sign of too high a rate? How do you use gradient accumulation? What do you log?

## 5. How do you evaluate a fine-tuned model?

**Short answer (what must be in the first 30 seconds):** Against strong baselines on an unseen realistic test set, with task metrics, format validity, general regressions, safety, cost and latency.

**Detailed answer:** The criteria are fixed before training. I compare paired results with intervals and read the cases that became worse. For open text, I use blind comparison by people and a calibrated judge. I also test inputs outside the training distribution, because tuned models can fail there with confidence. The final report recommends "use", "do not use" or "collect more data", with the reason.

**Be ready for:** What if quality is equal but cost is lower? How do you test forgetting? Who is in the blind comparison?

## 6. How does QLoRA work, and what are its limits?

**Short answer (what must be in the first 30 seconds):** It stores the frozen base in 4-bit NF4 and trains 16-bit LoRA adapters on top, which fits larger models on one GPU.

**Detailed answer:** During the forward pass, weights are dequantised to the compute type. Gradients flow through them to the adapters. Compared with LoRA on 16-bit weights it is slower per step, and there may be small differences if you merge into full-precision weights afterwards, so the final artefact must be evaluated and not only the training version. Long sequences can still exceed the memory because activations are unaffected.

**Be ready for:** What is gradient checkpointing for? What happens when you merge? When is it the wrong choice?

## 7. How do you deploy and operate a fine-tuned model?

**Short answer (what must be in the first 30 seconds):** Register model, adapter, base revision, template, data and evaluation together; release gradually; monitor; and plan retraining and retirement.

**Detailed answer:** The artefact includes tokeniser and chat template. CI runs the evaluation on the exact artefact that will be served. I compare in shadow mode, then release to a small share. Monitoring covers quality samples, format errors, input drift, latency and cost. Because new base models appear often, dataset and evaluation are maintained as reusable assets.

**Be ready for:** Merge or dynamic adapters? What triggers retraining? How do you roll back?

## 8. What legal and privacy questions do you check before training?

**Short answer (what must be in the first 30 seconds):** Right to use the data for this purpose, personal data, licence of the base model, terms for model outputs, and duties to document and delete.

**Detailed answer:** Customer conversations may have been collected for support and not for training. Personal data must be removed or have a legal basis, and memorisation must be tested with extraction attempts. Base licences can restrict use, size of company or naming. Outputs of commercial models may not be allowed for training competing models. I document the sources and involve legal early, since a trained model cannot simply be cleaned.

**Be ready for:** How do you test memorisation? What does data minimisation mean here? Who signs off?

## 9. Why might fine-tuning make a model worse?

**Short answer (what must be in the first 30 seconds):** Poor or inconsistent data, overfitting, wrong format or template, forgetting general skills, and weakened safety.

**Detailed answer:** The model imitates what it sees, including mistakes and gaps. Training too long leads to memorised phrases. A template mismatch between training and serving is a frequent and silent cause. Narrow data shifts general behaviour. Each has a test: data review, validation curves, tokenised example inspection, general benchmark subset and safety set.

**Be ready for:** Which of these do you check first? How do you separate data problems from training problems? How do you explain it to a client?

## 10. What is distillation, and when is it attractive?

**Short answer (what must be in the first 30 seconds):** Training a small model to imitate a larger one on your task. It is attractive for high volume, strict latency or private deployment of a narrow task.

**Detailed answer:** The large model labels or answers many real inputs, people review a sample, and the small model learns from them. Quality often comes close on narrow tasks and drops outside. The router can send uncertain cases to the teacher. Terms of use must allow it, and the pipeline must be repeatable because the task changes.

**Be ready for:** How do you choose inputs? How do you detect out-of-scope requests? How do you calculate the break-even?
