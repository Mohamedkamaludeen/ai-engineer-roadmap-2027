# Module 12 — Fine-Tuning and Model Adaptation

Decide when adapting a model is worth it, build a dataset that deserves the compute, train with LoRA or QLoRA, prove the improvement against strong baselines, and deploy the result responsibly.

**Stage:** AI Application Engineer · **Milestone:** You can run a controlled fine-tuning experiment end to end and report honestly whether it was worth doing.

## Learning objectives

- Choose between prompting, RAG, fine-tuning and combinations with explicit criteria
- Design, clean, split and document instruction datasets in the correct format
- Explain LoRA, QLoRA and other parameter-efficient methods, including memory arithmetic
- Configure, run and monitor a supervised fine-tuning job
- Evaluate against baselines, including regressions in general ability and safety
- Merge, quantise, version and serve adapted models
- Handle privacy, consent and licence questions for data and base models

## Prerequisites

- Module 05: training loops, optimisers, overfitting and mixed precision
- Module 06: tokenisation, chat templates and Hugging Face libraries
- Module 08: prompt evaluation; fine-tuning without a prompt baseline is not allowed here

## What changes for a software engineer

**You can reuse:**

- Treat training as a build: versioned inputs, reproducible steps, a tested artefact and a registry
- Release management, rollback and compatibility apply to adapters as to any binary

**You need to extend:**

- The dataset is the source code of the behaviour; review it as carefully
- A cheaper or better base model may appear before your project ends, so keep the dataset and evaluation as the lasting assets

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Deciding to fine-tune

*Most fine-tuning projects fail before training, because the problem was knowledge, context or unclear requirements.*

#### Prompting, RAG or fine-tuning `Core`

- [ ] When to use RAG vs fine-tuning
- [ ] Fine-tuning for behaviour, format and style
- [ ] RAG for facts that change or need sources
- [ ] Fine-tuning to shrink a model for cost and latency
- [ ] Combining both
- [ ] Prompt and few-shot baseline first
- [ ] Data availability test
- [ ] Maintenance cost of owning a model
- [ ] Break-even estimate
- [ ] Go or no-go criteria

**Validate yourself:**

1. *Explain:* Why is fine-tuning a poor way to teach changing facts?
2. *Apply:* Choose an approach: answers must follow a strict in-house report style; answers must reflect today's prices; a 70B model must be replaced by a small one for one narrow task.

#### Types of adaptation `Important`

- [ ] Continued pretraining on domain text
- [ ] Supervised fine-tuning
- [ ] Preference tuning (DPO and relatives)
- [ ] Reinforcement fine-tuning with graders `Advanced`
- [ ] Distillation from a larger model
- [ ] Embedding and reranker fine-tuning
- [ ] Classification heads
- [ ] Managed fine-tuning services vs own training

**Validate yourself:**

1. *Explain:* What does preference tuning need that supervised fine-tuning does not?
2. *Do:* Name the data format for supervised tuning, preference tuning and embedding tuning.

### 2. Datasets

*Hundreds of excellent examples usually beat tens of thousands of mediocre ones.*

#### Building the dataset `Core`

- [ ] Dataset preparation
- [ ] Instruction datasets
- [ ] Data sources: experts, logs, documents, synthetic
- [ ] Writing a labelling guideline
- [ ] Coverage of cases and edge cases
- [ ] Negative examples and refusals
- [ ] Synthetic data with review
- [ ] Rights to use model outputs
- [ ] Deduplication
- [ ] Removing personal data
- [ ] Quality review and agreement
- [ ] Dataset size planning
- [ ] Dataset card

**Validate yourself:**

1. *Explain:* Why must the dataset contain examples where the right answer is to decline or ask?
2. *Do:* Review 50 generated examples and calculate the share with factual, format or style errors.

#### Formatting and splitting `Core`

- [ ] Data formatting
- [ ] Chat format and templates
- [ ] Masking the prompt so only the answer is learned
- [ ] End-of-sequence token
- [ ] Maximum length and truncation
- [ ] Packing short examples `Important`
- [ ] Training datasets
- [ ] Validation datasets
- [ ] Test set from real traffic
- [ ] Splitting by source or customer
- [ ] Contamination checks
- [ ] Class and length balance

**Validate yourself:**

1. *Explain:* Why is the loss normally computed only on the assistant's tokens?
2. *Do:* Print one tokenised training example with its labels and mark the masked tokens.

### 3. Parameter-efficient methods

*LoRA made fine-tuning affordable. Know exactly what it trains and what it costs.*

#### LoRA and QLoRA `Core`

- [ ] PEFT
- [ ] Parameter-efficient fine-tuning
- [ ] Full fine-tuning and its memory
- [ ] LoRA: low-rank update matrices
- [ ] Rank, alpha and dropout
- [ ] Target modules
- [ ] Number of trainable parameters
- [ ] QLoRA: training adapters on a 4-bit base model
- [ ] Memory estimate for QLoRA
- [ ] Adapter files and sizes
- [ ] Several adapters on one base model
- [ ] Variants such as DoRA `Optional`
- [ ] Prompt and prefix tuning `Optional`

**Validate yourself:**

1. *Explain:* What exactly is trained in LoRA?
2. *Do:* Calculate the trainable parameters for LoRA with rank 8 on a 4096×4096 layer and compare with the full layer.

#### Quantization in training and serving `Important`

- [ ] Quantization
- [ ] 4-bit NF4 base weights
- [ ] Compute dtype
- [ ] Double quantisation `Advanced`
- [ ] Why gradients are not computed in 4-bit
- [ ] Quantising after merging
- [ ] Accuracy check after each conversion

**Validate yourself:**

1. *Explain:* Where are gradients computed in QLoRA?
2. *Do:* Estimate memory to QLoRA-train an 8B model with batch size 1 and short sequences.

### 4. Training

*Short, observed runs with one change at a time.*

#### Supervised fine-tuning runs `Core`

- [ ] Supervised fine-tuning
- [ ] Training configurations
- [ ] Learning rate ranges for LoRA
- [ ] Epochs and steps
- [ ] Effective batch size
- [ ] Warm-up and schedule
- [ ] Gradient checkpointing
- [ ] Monitoring training and validation loss
- [ ] Sampling outputs during training
- [ ] Early stopping
- [ ] Overfitting and memorisation
- [ ] Catastrophic forgetting
- [ ] Reproducibility: seed, versions and data hash
- [ ] Tools such as TRL, Axolotl or Unsloth
- [ ] Cost and time estimate

**Validate yourself:**

1. *Explain:* Training loss falls to 0.1 while validation loss rises after the first epoch. What do you do?
2. *Do:* Run a smoke test on 20 examples and show that the model can overfit them.

### 5. Evaluation

*The result must beat a good prompt, not an untuned model with a weak one.*

#### Proving improvement `Core`

- [ ] Evaluation plan before training
- [ ] Baselines: base model, best prompt, larger model
- [ ] Task metrics
- [ ] Format compliance
- [ ] Human or calibrated judge comparison
- [ ] Regression on general abilities
- [ ] Safety behaviour after tuning
- [ ] Out-of-distribution cases
- [ ] Error analysis by category
- [ ] Cost and latency comparison
- [ ] Decision report

**Validate yourself:**

1. *Explain:* Why must safety be tested again after harmless fine-tuning?
2. *Do:* Prepare a table that compares four systems: base with short prompt, base with best prompt, fine-tuned small model, and large model.

### 6. Deployment and responsibility

*Owning a model means owning its artefacts, risks and end of life.*

#### From adapter to service `Core`

- [ ] Model merging
- [ ] Serving with separate adapters
- [ ] Merge vs dynamic loading
- [ ] Conversion formats (safetensors, GGUF)
- [ ] Model deployment
- [ ] Model registry entry
- [ ] Compatibility of base version and adapter
- [ ] Chat template shipped with the model
- [ ] Canary release
- [ ] Monitoring and retraining triggers
- [ ] Rebasing on a new base model
- [ ] Combining several models by weight merging `Optional`

**Validate yourself:**

1. *Explain:* When do you serve adapters separately instead of merging?
2. *Do:* Merge an adapter and prove that the outputs of the merged and unmerged model agree on ten prompts.

#### Limits, privacy and licences `Core`

- [ ] Fine-tuning limitations
- [ ] Data privacy and licensing considerations
- [ ] Consent and purpose of the data
- [ ] Memorisation and extraction risk
- [ ] Deletion requests and retraining
- [ ] Licence of the base model
- [ ] Licence terms on using provider outputs for training
- [ ] Attribution and naming duties
- [ ] Documentation for audit
- [ ] Retirement plan

**Validate yourself:**

1. *Explain:* A customer asks for deletion of personal data that was used in training. Why is this difficult?
2. *Do:* Write the licence and data section of a model card for your adapter.

## Practical exercises

- Write the go or no-go memo for a fine-tuning idea before touching a GPU
- Build 300 training examples, review 50 by hand and list the defects found
- Train a LoRA adapter on a small model and compare it with a few-shot prompt on the same test set
- Provoke overfitting deliberately and document the signs
- Build Project 12 (Fine-Tuned Model Experiment)

## Assessments

- Multiple choice (19 questions): `assessments/mcq/12-fine-tuning.md`
- Interview questions (10): `assessments/interview/12-fine-tuning.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/12-fine-tuning.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/12-fine-tuning.md`

## Related projects

- Project 12 — Fine-Tuned Model Experiment: `projects/12-fine-tuning/README.md`

## Completion criteria

- [ ] All 106 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 20 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can run a controlled fine-tuning experiment end to end and report honestly whether it was worth doing.
