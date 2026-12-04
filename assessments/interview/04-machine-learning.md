# Interview questions — Module 04: Machine Learning Fundamentals

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/04-machine-learning.md`

## 1. Explain the bias-variance trade-off with a practical diagnosis.

*Beginner · Generalisation*

**Follow-up questions**

- What does a learning curve look like in each case?
- Does more data always help?
- How do large neural networks complicate the classical picture?

**Scenario:** Your team plans to label 50,000 more rows at high cost. Training error equals validation error. What do you advise?

## 2. Precision or recall: how do you decide?

*Beginner · Evaluation*

**Follow-up questions**

- When is F1 a poor choice?
- How does prevalence change precision?
- How would you set the threshold?

**Scenario:** The compliance team wants 100% recall on a moderation model. How do you respond?

## 3. How do you make sure that an offline evaluation predicts production performance?

*Intermediate · The modelling workflow*

**Follow-up questions**

- What is training-serving skew?
- What if online and offline disagree?
- How long should shadow mode run?

**Scenario:** Offline AUC improved by two points and conversions did not move. Give four possible explanations.

## 4. Compare random forests and gradient boosting.

*Intermediate · Trees and ensembles*

**Follow-up questions**

- How does early stopping work?
- What happens with noisy labels?
- How would you explain a single prediction?

**Scenario:** A boosted model improved AUC by 0.003 over logistic regression. Would you ship it?

## 5. How do you tune hyperparameters responsibly on a limited budget?

*Intermediate · Generalisation*

**Follow-up questions**

- Which parameters matter most in boosting?
- What is nested cross-validation for?
- How do you avoid overfitting the validation set?

**Scenario:** A colleague reports a gain of 0.4 points after 1,000 trials. Which questions do you ask?

## 6. How do you handle a dataset with 1% positive examples?

*Intermediate · Evaluation*

**Follow-up questions**

- What does oversampling before splitting cause?
- How does weighting affect calibration?
- When is anomaly detection better?

**Scenario:** A colleague balanced both the training and test sets to 50/50 and reports 94% precision. What is wrong with the claim?

## 7. What makes a good feature, and how do you decide to remove one?

*Intermediate · Features and preprocessing*

**Follow-up questions**

- How do correlated features affect importance?
- What is target encoding and its risk?
- How do you document a feature?

**Scenario:** The best feature comes from a vendor who is raising prices fivefold. How do you decide whether to keep it?

## 8. What is probability calibration, and when does it matter?

*Advanced · Evaluation*

**Follow-up questions**

- How does resampling affect calibration?
- Can you calibrate an LLM classifier?
- How much data does isotonic regression need?

**Scenario:** A pricing system multiplies the model's probability by the loss amount and is consistently unprofitable, although its AUC is excellent. Explain.

## 9. When would you replace an LLM classifier with a classical model?

*Advanced · Classical ML and LLMs*

**Follow-up questions**

- How do you choose the confidence threshold?
- What quality loss is acceptable?
- How do you add a new category later?

**Scenario:** An LLM classifier costs 60,000 a month at 93% accuracy. Draft the plan and the success criteria for the replacement.

## 10. Explain the difference between classical ML engineering and LLM application engineering.

*Beginner · What machine learning is*

**Follow-up questions**

- Where do they overlap?
- Which skills from software engineering transfer?
- Which failure modes are unique to each?

**Scenario:** A job description asks for an "AI Engineer" with both fraud scoring and chatbot experience. How would you describe one system that needs both?
