# Interview questions — Module 15: Cloud AI Engineering

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/15-cloud-ai.md`

## 1. Design a RAG application on a cloud of your choice and translate it to another cloud.

*Intermediate · Cloud AI architecture*

**Follow-up questions**

- Which part is hardest to port?
- Where do you keep tenants apart?
- What does it cost at low use?

**Scenario:** The client uses Azure for identity and AWS for data. What do you recommend?

## 2. How do you handle secrets and identity for an AI service?

*Beginner · Identity, secrets and networking*

**Follow-up questions**

- How do you rotate without downtime?
- What if a key leaks?
- How do you audit model access?

**Scenario:** A provider API key was found in a notebook in a public repository. Describe the next hour.

## 3. How do you choose between managed model API, managed endpoint and self-hosting in the cloud?

*Intermediate · Compute*

**Follow-up questions**

- What is the break-even method?
- How do you plan for GPU shortage?
- How do you handle model retirement?

**Scenario:** Traffic is 2 requests per second by day and zero at night. Compare the three options roughly.

## 4. How do you control the cost of an AI workload in the cloud?

*Intermediate · Operations*

**Follow-up questions**

- What do you do about a sudden peak?
- When do you commit to reservations?
- How do you allocate shared costs?

**Scenario:** The bill is 38,000 instead of 9,000. You have read access to billing and logs. How do you proceed?

## 5. How do you build a private AI architecture without public endpoints?

*Advanced · Identity, secrets and networking*

**Follow-up questions**

- What breaks most often?
- How do developers work with it?
- Does it replace encryption?

**Scenario:** Security demands "no data over the internet", and the chosen model exists only in another region. Options?

## 6. How do you structure Terraform for an AI platform?

*Intermediate · Delivery*

**Follow-up questions**

- How do you manage secrets?
- How do you import existing resources?
- When would you use another tool?

**Scenario:** Two engineers applied different plans at the same time, and the state is damaged. What now?

## 7. What does disaster recovery mean for an AI application?

*Advanced · Security and resilience*

**Follow-up questions**

- What are RTO and RPO?
- What is the cheapest acceptable standby?
- Who declares the disaster?

**Scenario:** The region with your model is down for 6 hours. Your standby region has zero quota. What can you still offer?

## 8. Which signals do you monitor in the cloud beyond CPU and memory?

*Intermediate · Operations*

**Follow-up questions**

- How do you limit the cost of logs?
- Where do you store prompts?
- Which alerts wake someone?

**Scenario:** Users see old answers, and all services are healthy. Which metric would have shown it?

## 9. Serverless, containers or Kubernetes for an LLM-backed API?

*Beginner · Compute*

**Follow-up questions**

- How do you handle cold starts?
- Where do background jobs run?
- How do you test limits?

**Scenario:** The gateway timeout is 30 seconds and some answers take 50. Give three solutions.

## 10. Is multi-cloud a good strategy for AI?

*Advanced · Cloud AI architecture*

**Follow-up questions**

- What is data gravity?
- How do you measure portability?
- What would you never abstract?

**Scenario:** The board wants "no dependency on one provider" after an outage. Translate this into realistic measures.
