# Validation answers — Module 12: Fine-Tuning and Model Adaptation

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Deciding to fine-tune

### Prompting, RAG or fine-tuning

1. *Explain:* Why is fine-tuning a poor way to teach changing facts?

   **Expected:** Facts are stored diffusely and are recalled unreliably, they cannot be cited, deleted or updated without retraining, and training on unknown facts can encourage guessing.

2. *Apply:* Choose an approach: answers must follow a strict in-house report style; answers must reflect today's prices; a 70B model must be replaced by a small one for one narrow task.

   **Expected:** Fine-tuning or examples; tool or RAG; distillation through fine-tuning a small model.

### Types of adaptation

1. *Explain:* What does preference tuning need that supervised fine-tuning does not?

   **Expected:** Pairs or rankings of answers, saying which of two outputs is better, instead of one target answer.

2. *Do:* Name the data format for supervised tuning, preference tuning and embedding tuning.

   **Expected:** Conversation with target answer; prompt with chosen and rejected answer; query with positive and negative passages.

## 2. Datasets

### Building the dataset

1. *Explain:* Why must the dataset contain examples where the right answer is to decline or ask?

   **Expected:** The model copies the distribution it sees. Without such examples it learns to answer always, even if information is missing.

2. *Do:* Review 50 generated examples and calculate the share with factual, format or style errors.

   **Expected:** You have an error rate and a decision: fix the generator, correct by hand or discard.

### Formatting and splitting

1. *Explain:* Why is the loss normally computed only on the assistant's tokens?

   **Expected:** The goal is to learn to answer. Training on user and system text spends capacity on reproducing prompts and can change behaviour in undesired ways.

2. *Do:* Print one tokenised training example with its labels and mark the masked tokens.

   **Expected:** All prompt tokens have the ignore label (for example −100), and the answer including the end token has real ids.

## 3. Parameter-efficient methods

### LoRA and QLoRA

1. *Explain:* What exactly is trained in LoRA?

   **Expected:** The original weights stay frozen. For chosen linear layers, two small matrices A and B are trained, and their scaled product is added to the layer's output.

2. *Do:* Calculate the trainable parameters for LoRA with rank 8 on a 4096×4096 layer and compare with the full layer.

   **Expected:** 8 × (4096 + 4096) = 65,536 versus 16.8 million, about 0.4%.

### Quantization in training and serving

1. *Explain:* Where are gradients computed in QLoRA?

   **Expected:** In 16-bit precision for the adapter weights. The frozen 4-bit weights are converted to the compute type during the forward pass.

2. *Do:* Estimate memory to QLoRA-train an 8B model with batch size 1 and short sequences.

   **Expected:** About 4–5 GB for the 4-bit weights plus adapters, optimiser state, activations and overhead, so roughly 8–12 GB depending on length and checkpointing.

## 4. Training

### Supervised fine-tuning runs

1. *Explain:* Training loss falls to 0.1 while validation loss rises after the first epoch. What do you do?

   **Expected:** Stop at the best validation checkpoint and reduce epochs, rank or learning rate, or add more varied data. The model is memorising.

2. *Do:* Run a smoke test on 20 examples and show that the model can overfit them.

   **Expected:** The outputs on these examples match the targets, which proves that format, masking and training code work.

## 5. Evaluation

### Proving improvement

1. *Explain:* Why must safety be tested again after harmless fine-tuning?

   **Expected:** Training changes behaviour broadly. Even benign data can weaken refusals, so safety cases belong in the evaluation.

2. *Do:* Prepare a table that compares four systems: base with short prompt, base with best prompt, fine-tuned small model, and large model.

   **Expected:** Columns are quality with interval, format validity, p95 latency and cost per 1,000 requests.

## 6. Deployment and responsibility

### From adapter to service

1. *Explain:* When do you serve adapters separately instead of merging?

   **Expected:** When many variants, for example one per customer, share one base model on the same GPU. A single variant is simpler and slightly faster when merged.

2. *Do:* Merge an adapter and prove that the outputs of the merged and unmerged model agree on ten prompts.

   **Expected:** Greedy outputs or logits are equal within tolerance. If they differ, check dtype, scaling or the base revision.

### Limits, privacy and licences

1. *Explain:* A customer asks for deletion of personal data that was used in training. Why is this difficult?

   **Expected:** Information is spread through the weights and cannot be deleted selectively with certainty. You may have to retrain without the data, so it is better to remove personal data beforehand and keep track of sources.

2. *Do:* Write the licence and data section of a model card for your adapter.

   **Expected:** It names the base model and licence, the data sources with legal basis, excluded data, known risks and permitted use.
