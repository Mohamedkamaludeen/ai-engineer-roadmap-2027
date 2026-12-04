# Interview questions — Module 05: Deep Learning

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/05-deep-learning.md`

## 1. Explain backpropagation to a backend engineer.

*Beginner · Learning: backpropagation and optimisation*

**Follow-up questions**

- Why are activations stored?
- What is the cost relative to the forward pass?
- What can go wrong in very deep networks?

**Scenario:** A colleague proposes estimating gradients by changing each weight slightly and measuring the loss. Explain why this is useful for testing but not for training.

## 2. Your loss is not decreasing. What is your debugging order?

*Beginner · Making training work*

**Follow-up questions**

- What does loss = ln(C) tell you?
- How do you spot label misalignment?
- What do NaNs usually mean?

**Scenario:** Training worked yesterday, and today the loss is stuck after a data pipeline refactor. Where do you look first?

## 3. Compare SGD with momentum and AdamW.

*Intermediate · Learning: backpropagation and optimisation*

**Follow-up questions**

- Why is weight decay decoupled?
- Why use warm-up?
- How does optimiser state affect checkpoint size?

**Scenario:** You resume from a checkpoint and the loss jumps. What was probably not saved?

## 4. How does dropout work, and how does it interact with inference?

*Intermediate · Making training work*

**Follow-up questions**

- What other layers behave differently in eval mode?
- How would you use dropout for uncertainty estimates?
- Where would you place it?

**Scenario:** The same request returns different scores in production. List the possible sources of randomness.

## 5. Write the skeleton of a PyTorch training loop and explain each line.

*Intermediate · PyTorch fundamentals*

**Follow-up questions**

- Where does mixed precision go?
- How do you handle the last smaller batch?
- When would you use a trainer library?

**Scenario:** A colleague's loop calls loss.item() and appends loss tensors to a list. Memory grows every step. Which of the two is the cause and why?

## 6. GPU utilisation is low. How do you find the bottleneck?

*Intermediate · Hardware and efficiency*

**Follow-up questions**

- What does pinned memory do?
- Why does .item() slow training?
- How does batch size affect utilisation?

**Scenario:** Doubling the number of GPUs improved throughput by only 10%. Give three explanations.

## 7. When do you use feature extraction and when full fine-tuning?

*Intermediate · Architectures and transfer*

**Follow-up questions**

- What preprocessing must match?
- What is catastrophic forgetting?
- How do licences affect your choice?

**Scenario:** Fine-tuning made results worse than the frozen model. What do you suspect?

## 8. Explain vanishing and exploding gradients and the modern remedies.

*Advanced · Making training work*

**Follow-up questions**

- Why did LSTMs help?
- What does the gradient norm look like before a NaN?
- Does clipping bias the update?

**Scenario:** A run diverges at step 12,000 after being stable. What evidence do you collect before restarting?

## 9. Estimate the memory needed to train a 1-billion-parameter model with AdamW in mixed precision.

*Advanced · Hardware and efficiency*

**Follow-up questions**

- What changes for inference only?
- How does sharded training distribute this?
- How would you verify the estimate?

**Scenario:** You have one 24 GB GPU and must fine-tune a 7B model. What is your plan?

## 10. How do you explain the relationship between PyTorch, TensorFlow, Keras and JAX?

*Beginner · Architectures and transfer*

**Follow-up questions**

- When would you choose Keras?
- What does ONNX convert and what does it not?
- How do you assess a framework's risk?

**Scenario:** You inherit a TensorFlow model in production and the team knows PyTorch. Do you rewrite it?
