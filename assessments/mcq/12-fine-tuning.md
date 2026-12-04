# Multiple choice — Module 12: Fine-Tuning and Model Adaptation

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/12-fine-tuning.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Deciding to fine-tune*

Which need is the best reason for fine-tuning?

- **A.** A consistent output style that long prompts do not achieve reliably
- **B.** Knowledge of yesterday's stock levels
- **C.** Access to a customer's private account
- **D.** Answers that cite the newest version of internal documents with page numbers

## Question 2

*Intermediate · Deciding to fine-tune*

Which step must come before fine-tuning?

- **A.** Removing the evaluation set to save time
- **B.** Collecting as many training examples as possible from production
- **C.** A strong prompt baseline measured on a fixed test set
- **D.** Buying a GPU cluster

## Question 3

*Advanced · Deciding to fine-tune*

A narrow extraction task runs on a large model with excellent quality and high cost. What is the most promising use of fine-tuning?

- **A.** Fine-tune the large model further, so that it needs fewer tokens for each answer and becomes cheaper
- **B.** Use a higher temperature with the large model
- **C.** Fine-tune the small model on random web text
- **D.** Train a small model on reviewed outputs of the large one, if the licence allows it

## Question 4

*Beginner · Datasets*

In a supervised instruction dataset, what is the target the model learns to produce?

- **A.** The assistant's answer in each example
- **B.** The system prompt
- **C.** The user's question
- **D.** A similarity score

## Question 5

*Intermediate · Datasets*

After fine-tuning, the model writes a correct answer and then continues endlessly with invented user questions. What was probably wrong?

- **A.** The end-of-sequence token was missing or masked in the training examples
- **B.** The validation set was too large
- **C.** The learning rate was too low, so the model did not learn the complete format of a conversation
- **D.** The rank was too low

## Question 6

*Intermediate · Datasets*

2,000 training examples are paraphrases of 100 original tickets, and the test set was sampled randomly from all of them. What follows?

- **A.** Paraphrases cannot be used at all
- **B.** Test results are too optimistic because near-copies are in both sets
- **C.** Training will fail technically
- **D.** The model will overfit, so the rank of the adapter must be increased before the next run

## Question 7

*Advanced · Datasets*

Which dataset is likely to give the better result for a tone-of-voice task?

- **A.** 60,000 encyclopaedia paragraphs
- **B.** 600 examples written or corrected by the editorial team with edge cases
- **C.** 60,000 raw chat logs from all teams, because volume averages out individual mistakes
- **D.** 600 texts about one product, written by the same person in one afternoon

## Question 8

*Beginner · Parameter-efficient methods*

What does LoRA keep frozen?

- **A.** The training data order
- **B.** The small A and B matrices, after the first epoch
- **C.** The original weights of the base model
- **D.** The optimiser state

## Question 9

*Intermediate · Parameter-efficient methods*

How many parameters does a LoRA update with rank 16 add to a linear layer with 4096 inputs and 1024 outputs?

- **A.** 65,536
- **B.** 81,920
- **C.** 4,194,304
- **D.** 256

## Question 10

*Advanced · Parameter-efficient methods*

In QLoRA, why can a model be trained whose full-precision weights do not fit on the GPU?

- **A.** Half of the layers are deleted
- **B.** The base model is stored on disk during training
- **C.** All gradients are calculated in 4-bit precision, which reduces the memory for every weight in the model by a factor of eight
- **D.** The frozen base is stored in 4-bit and only small adapters need gradients and optimiser state

## Question 11

*Intermediate · Parameter-efficient methods*

Doubling LoRA's rank from 16 to 32 gives no better validation result. What is the sensible conclusion?

- **A.** Validation is broken
- **B.** Capacity is not the limit; look at data, learning rate or the problem definition
- **C.** Increase the rank step by step up to 512, because the benefit often appears only at high values
- **D.** LoRA does not work with transformers

## Question 12

*Beginner · Training*

What is the purpose of a smoke test on 20 examples before the long run?

- **A.** To save the test set
- **B.** To choose the final learning rate exactly
- **C.** To prove that data format, masking and training code can learn at all
- **D.** To estimate the final quality before you pay for the long run

## Question 13

*Intermediate · Training*

Validation loss is lowest at step 600, and training continued to step 2,000 with rising validation loss. Which checkpoint should you examine first?

- **A.** The one near step 600
- **B.** The first one
- **C.** The last one
- **D.** The average of all weights

## Question 14

*Advanced · Training*

A model fine-tuned on short product answers can no longer write longer general text well. What is this called, and what helps?

- **A.** Data drift; collect newer product questions and repeat the training with a higher learning rate
- **B.** Quantisation error; use 8-bit
- **C.** Catastrophic forgetting; mix in general examples, train less or route only the specific task to it
- **D.** Underfitting; train longer

## Question 15

*Intermediate · Evaluation*

Which comparison shows most fairly whether fine-tuning was worthwhile?

- **A.** Fine-tuned model against the same base model with the short prompt that was used in the first prototype
- **B.** Training loss before and after
- **C.** Opinions from the team that trained it
- **D.** Fine-tuned model against the best prompt on the base model and a larger model, on the same unseen test set

## Question 16

*Advanced · Evaluation*

After tuning on harmless customer service data, the model answers dangerous requests that it used to refuse. What should you conclude?

- **A.** Fine-tuning can weaken safety behaviour, so safety tests and mitigations belong to every run
- **B.** The base model was never safe, and the dangerous answers were only hidden by its long system prompt
- **C.** The evaluation is wrong because the data was harmless
- **D.** The data secretly contained dangerous texts

## Question 17

*Beginner · Deployment and responsibility*

When is it useful to serve LoRA adapters without merging them?

- **A.** When the model must run without a GPU
- **B.** When no base model is available
- **C.** When many customer-specific variants share one base model on the same GPU
- **D.** When one variant serves all users and latency is most important

## Question 18

*Intermediate · Deployment and responsibility*

An adapter was trained on revision A of the base model and is loaded on revision B. What is the risk?

- **A.** It always stops with an exception, because the checksums of base and adapter do not match
- **B.** The adapter adjusts itself
- **C.** The licence becomes invalid automatically
- **D.** Quality can degrade silently because the adapter was trained for other weights

## Question 19

*Advanced · Deployment and responsibility*

Which record is most important if someone requests deletion of their data from a fine-tuned model?

- **A.** The number of GPU hours
- **B.** The name of the person who trained it
- **C.** The complete configuration of every training run, including learning rate, rank and seed
- **D.** Which sources and records were in which dataset version and which models used it
