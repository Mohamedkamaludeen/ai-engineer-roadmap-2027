# Interview questions — Module 18: AI System Design and Architecture

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/18-ai-system-design.md`

## 1. Design a customer support assistant for an online shop with 3 million customers. It answers questions and can change orders.

*Advanced · Interview scenarios*

**Follow-up questions**

- How do you prevent wrong refunds?
- What happens during a model outage?
- How do you support Arabic?

**Scenario:** After release, resolution is 55%, but customer satisfaction falls in the group that was handed over. What do you investigate?

## 2. Design enterprise search with answers over 30 million documents from 12 systems with permissions.

*Advanced · Interview scenarios*

**Follow-up questions**

- How do you handle a document that is in three systems?
- What do you do about 240 million chunks and cost?
- How do you roll out?

**Scenario:** Legal discovers that salaries can be found through a clever question. What was the likely failure, and which control would have stopped it?

## 3. Design real-time moderation for a chat app with 20,000 messages per second.

*Advanced · Interview scenarios*

**Follow-up questions**

- What happens during live events?
- How do you handle context over several messages?
- How do you protect moderators?

**Scenario:** A minority dialect is blocked three times more often. What do you change in the short and long term?

## 4. How do you turn "we want AI in our product" into requirements?

*Intermediate · Requirements and framing*

**Follow-up questions**

- How do you say no?
- Who must be in the room?
- What is a good pilot?

**Scenario:** The CEO saw a demo of a travel agent and wants one for your B2B accounting software in 8 weeks. How do you lead the conversation?

## 5. Show how you estimate the cost and capacity of an LLM feature in two minutes.

*Intermediate · Estimation*

**Follow-up questions**

- How does caching change it?
- What if 5% of users cause 60%?
- When does self-hosting make sense?

**Scenario:** Finance has approved 3,000 per month. Which levers do you use, and in which order?

## 6. How do you design for provider or model failure?

*Advanced · Quality attributes*

**Follow-up questions**

- How do you avoid switching back and forth?
- What about running conversations?
- How do you communicate it?

**Scenario:** Both providers are slow at the same time. What does your product do?

## 7. Design multi-tenancy for an AI platform.

*Advanced · Quality attributes*

**Follow-up questions**

- How do you do tenant-specific prompts?
- What do you share safely?
- How do you find leaks?

**Scenario:** One tenant wants its own fine-tuned model and another forbids any use of its data. How does the platform support both?

## 8. What does an evaluation architecture look like?

*Intermediate · Evaluation and operations by design*

**Follow-up questions**

- How do you keep it cheap?
- How do you evaluate tools with side effects?
- What happens when the judge changes?

**Scenario:** The team says evaluation slows them down. How do you redesign it?

## 9. When is an agent architecture justified in a design?

*Intermediate · Core architectures*

**Follow-up questions**

- Where do you put the memory?
- How do you limit cost?
- What is the failure rate of long chains?

**Scenario:** The interviewer insists on a multi-agent design. How do you handle it without being stubborn?

## 10. How do you compare two architectures and recommend one?

*Advanced · Evaluation and operations by design*

**Follow-up questions**

- How do you deal with strong opinions?
- What if the data is missing?
- How do you handle sunk cost?

**Scenario:** Half a year later, the main reason for your decision is no longer true. What do you do?
