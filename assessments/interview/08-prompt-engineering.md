# Interview questions — Module 08: Prompt Engineering and LLM Application Development

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/08-prompt-engineering.md`

## 1. How do you write and improve a production prompt?

*Beginner · Prompt foundations*

**Follow-up questions**

- When do you add examples?
- How do you avoid overfitting the test set?
- When do you stop?

**Scenario:** A prompt has grown to 4,000 words of exceptions added after incidents. How do you refactor it?

## 2. How do you get reliable structured data from an LLM?

*Intermediate · Structured output*

**Follow-up questions**

- What do you do with truncated output?
- How do you version the schema?
- Why are self-reported confidence scores weak?

**Scenario:** Contract extraction is 98% schema-valid and 81% correct. Where do you invest?

## 3. Walk me through tool calling, including security.

*Intermediate · Tool calling*

**Follow-up questions**

- How do you handle parallel calls?
- What if the model invents a tool?
- How do you test selection?

**Scenario:** An assistant issued 14 refunds for one request. What was missing in the design?

## 4. What is context engineering, and why does it matter more than wording?

*Intermediate · Context engineering*

**Follow-up questions**

- How do you handle conflicting sources?
- Where do you place the question in a long prompt?
- How do you treat old conversation turns?

**Scenario:** After connecting five data sources, answer quality fell. How do you find out why?

## 5. How do you defend an LLM application against prompt injection?

*Advanced · Context engineering*

**Follow-up questions**

- What is the risk of rendering Markdown images?
- How does a dual-model design help?
- How do you measure progress?

**Scenario:** Your email assistant can read mail and send mail. Which attack worries you, and how do you redesign it?

## 6. How do you test something that gives different answers each time?

*Intermediate · Managing prompts as software*

**Follow-up questions**

- How do you avoid flaky pipelines?
- When can a model judge be trusted?
- How large is the set?

**Scenario:** A prompt change passes CI, but users complain about tone. What was missing?

## 7. Design the client layer between your application and several model providers.

*Intermediate · Reliability, latency and cost*

**Follow-up questions**

- Where do you put rate limits?
- How do you handle streaming in the interface?
- Build or adopt?

**Scenario:** The primary provider is slow, not down: p95 rose from 3 s to 25 s. How does your layer react?

## 8. Explain the caching layers available for LLM applications.

*Advanced · Reliability, latency and cost*

**Follow-up questions**

- How do you invalidate after a document update?
- How do you prevent leakage between tenants?
- What hit rate makes it worthwhile?

**Scenario:** After enabling caching, one customer sees another customer's data in an answer. What happened, and what do you do in the first hour?

## 9. When do you use one call, a chain, or an agent?

*Intermediate · Reliability, latency and cost*

**Follow-up questions**

- How do you validate between steps?
- What is the failure rate of a five-step chain at 95% per step?
- How do you go back from an agent to a chain?

**Scenario:** A colleague proposes a seven-agent system to answer HR policy questions. What do you ask?

## 10. How do you reduce the cost of an LLM feature without hurting quality?

*Beginner · Reliability, latency and cost*

**Follow-up questions**

- Which metric do you show finance?
- When is batching possible?
- What limits do you set per tenant?

**Scenario:** Costs tripled in a week with the same number of users. What are your first three queries?
