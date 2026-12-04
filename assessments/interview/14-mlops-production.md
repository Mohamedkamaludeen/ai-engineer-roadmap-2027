# Interview questions — Module 14: Production AI Engineering and MLOps

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/14-mlops-production.md`

## 1. How do you take a model from a notebook to production?

*Beginner · Serving models*

**Follow-up questions**

- What do you test?
- Which part usually takes longest?
- When is batch enough?

**Scenario:** A data scientist hands you a 900 MB pickle file and "it worked on my laptop". What are your first steps?

## 2. Compare shadow, canary, blue-green and A/B testing.

*Intermediate · Release strategies*

**Follow-up questions**

- How do you handle side effects in shadow mode?
- What is a sticky assignment?
- What do you do with sessions during a switch?

**Scenario:** You must release a new ranking model on the busiest shopping week. Which strategy do you choose and why?

## 3. Explain the kinds of drift and how you respond.

*Intermediate · Monitoring and drift*

**Follow-up questions**

- Which tests do you use?
- How do you avoid alert fatigue?
- When is drift harmless?

**Scenario:** PSI is above the threshold for 30 of 200 features after a marketing campaign. What do you do?

## 4. How do you scale LLM inference on Kubernetes?

*Intermediate · GPU and scale*

**Follow-up questions**

- How do you reduce cold starts?
- What about spot GPUs?
- How do you calculate the replicas?

**Scenario:** Every morning at 9:00, p95 rises to 40 seconds for ten minutes. What are your options?

## 5. What do you version in an AI system?

*Intermediate · Versioning and experiment management*

**Follow-up questions**

- How do you version data of several terabytes?
- What about external models?
- How do you roll back an index?

**Scenario:** A regulator asks why a customer was rejected on 14 March. Which steps lead to the answer?

## 6. How do you reduce cost for a GPU-based service without losing reliability?

*Advanced · GPU and scale*

**Follow-up questions**

- Which metric do you show finance?
- What are the risks of spot instances?
- When is scale to zero right?

**Scenario:** Average GPU utilisation is 12%, and the CFO asks why 8 GPUs are needed. What do you answer, and what do you change?

## 7. Design the reliability concept for a service that depends on an external model API.

*Advanced · Reliability and observability*

**Follow-up questions**

- What is hedging and when is it harmful?
- How do you detect partial failure?
- Who decides on switching?

**Scenario:** The provider returns correct responses, but 15 times slower. Why do error-based breakers not help, and what does?

## 8. What belongs in CI/CD for AI compared with normal CI/CD?

*Intermediate · Pipelines and automation*

**Follow-up questions**

- How do you deal with non-determinism?
- Where do secrets live?
- Who approves?

**Scenario:** A pipeline takes 5 hours, so the team skips it. How do you restructure it?

## 9. How do you decide when to retrain?

*Advanced · Monitoring and drift*

**Follow-up questions**

- How do you choose the window?
- What if labels are biased?
- When do you automate promotion?

**Scenario:** Retraining every day costs 2,000 a month and improves the metric by 0.1%. What do you recommend?

## 10. Describe an incident with an AI system and how you would run it.

*Intermediate · Reliability and observability*

**Follow-up questions**

- How do you set severity if the system is "up"?
- What do you log for later?
- How do you tell customers?

**Scenario:** For six hours, the assistant gave outdated prices to 2,300 users. Write the first internal message.
