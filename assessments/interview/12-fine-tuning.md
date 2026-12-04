# Interview questions — Module 12: Fine-Tuning and Model Adaptation

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/12-fine-tuning.md`

## 1. RAG or fine-tuning: how do you decide?

*Beginner · Deciding to fine-tune*

**Follow-up questions**

- Can fine-tuning reduce hallucination?
- How do they work together?
- What is the cheapest experiment?

**Scenario:** A client wants to "train the AI on our 20,000 PDFs". How do you clarify the request?

## 2. Explain LoRA in detail.

*Intermediate · Parameter-efficient methods*

**Follow-up questions**

- Why is B initialised with zero?
- What does alpha do?
- When is full fine-tuning better?

**Scenario:** An adapter has no visible effect at all after loading. List the possible reasons.

## 3. How do you build a good fine-tuning dataset?

*Intermediate · Datasets*

**Follow-up questions**

- How many examples do you start with?
- What do you do with conflicting labels?
- How do you detect contamination?

**Scenario:** Two experts give different answers to 25% of the cases. Do you continue with training?

## 4. Which hyperparameters matter most in LoRA training?

*Intermediate · Training*

**Follow-up questions**

- What is the sign of too high a rate?
- How do you use gradient accumulation?
- What do you log?

**Scenario:** You have budget for three runs. Which do you choose?

## 5. How do you evaluate a fine-tuned model?

*Advanced · Evaluation*

**Follow-up questions**

- What if quality is equal but cost is lower?
- How do you test forgetting?
- Who is in the blind comparison?

**Scenario:** The tuned model wins on your test set, but users prefer the old one. What may have happened?

## 6. How does QLoRA work, and what are its limits?

*Advanced · Parameter-efficient methods*

**Follow-up questions**

- What is gradient checkpointing for?
- What happens when you merge?
- When is it the wrong choice?

**Scenario:** The model performed well in training evaluation and worse after merging and converting. How do you find the cause?

## 7. How do you deploy and operate a fine-tuned model?

*Intermediate · Deployment and responsibility*

**Follow-up questions**

- Merge or dynamic adapters?
- What triggers retraining?
- How do you roll back?

**Scenario:** A new base model with a simple prompt now beats your tuned model. What do you recommend?

## 8. What legal and privacy questions do you check before training?

*Advanced · Deployment and responsibility*

**Follow-up questions**

- How do you test memorisation?
- What does data minimisation mean here?
- Who signs off?

**Scenario:** After release, the model repeats a customer's phone number. What do you do today and next week?

## 9. Why might fine-tuning make a model worse?

*Beginner · Evaluation*

**Follow-up questions**

- Which of these do you check first?
- How do you separate data problems from training problems?
- How do you explain it to a client?

**Scenario:** Answers became shorter and less polite after tuning, although the task score increased. Is it a success?

## 10. What is distillation, and when is it attractive?

*Intermediate · Deciding to fine-tune*

**Follow-up questions**

- How do you choose inputs?
- How do you detect out-of-scope requests?
- How do you calculate the break-even?

**Scenario:** The teacher makes systematic mistakes in 3% of cases. What happens to the student, and how do you prevent it?
