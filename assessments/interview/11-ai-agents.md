# Interview questions — Module 11: AI Agents and Agentic Systems

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/11-ai-agents.md`

## 1. When would you use an agent, and when not?

*Beginner · Agent foundations*

**Follow-up questions**

- How would you convince a stakeholder who wants an "agent"?
- What is the autonomy spectrum?
- How do you reduce autonomy later?

**Scenario:** A bank wants an agent that processes loan applications from start to finish. Which parts would you give to a model?

## 2. Describe an agent loop and its essential limits.

*Intermediate · Agent foundations*

**Follow-up questions**

- How do you detect a lack of progress?
- Where do you handle errors?
- What do you show the user meanwhile?

**Scenario:** Last night one run used 900 model calls. Explain which controls you add and at which level.

## 3. How do you design memory for an agent?

*Intermediate · State and memory*

**Follow-up questions**

- What is memory poisoning?
- How do you handle deletion requests?
- Files or vectors?

**Scenario:** A user moved to another country, and the assistant still uses the old address from memory. What is missing?

## 4. What is MCP, and what are its risks?

*Intermediate · Tools and actions*

**Follow-up questions**

- When do you write a server rather than a function?
- How do you authenticate remotely?
- What happens with 200 tools?

**Scenario:** Developers connect random community servers to the coding assistant. What policy and technical controls do you introduce?

## 5. Single agent or multi-agent: how do you decide?

*Advanced · Orchestration*

**Follow-up questions**

- How do you resolve conflicting results?
- How do you trace across agents?
- What is a supervisor's risk?

**Scenario:** A demo with a "CEO agent", "architect agent" and "tester agent" impressed your manager. How do you evaluate it?

## 6. How do you secure an agent that reads untrusted content?

*Advanced · Control and safety*

**Follow-up questions**

- Why are confirmations not sufficient?
- How do you handle links and images?
- How do you measure security?

**Scenario:** A calendar invitation contains instructions, and your assistant forwarded internal notes. Walk through the incident.

## 7. How do you evaluate an agent before release?

*Intermediate · Evaluation and operations*

**Follow-up questions**

- How many repetitions?
- How do you judge text results?
- How do you test after release?

**Scenario:** The agent passes 92% of the tests. In the other 8% it says that it has finished although it has not. Do you release?

## 8. How do you design human-in-the-loop without making the product useless?

*Intermediate · Control and safety*

**Follow-up questions**

- Who may approve?
- What happens after a timeout?
- How do you raise autonomy over time?

**Scenario:** Support staff approve 600 drafts a day, and one offensive email was sent. What do you change?

## 9. How do you handle failures in long-running agents?

*Advanced · Evaluation and operations*

**Follow-up questions**

- How do you test a crash?
- How do you migrate running tasks?
- What is exactly-once in practice?

**Scenario:** After a deployment, 120 running tasks have a state format that the new version cannot read. What now, and what next time?

## 10. Explain common orchestration patterns with an example for each.

*Beginner · Orchestration*

**Follow-up questions**

- Which one is easiest to test?
- Where do you validate?
- How do you limit an optimiser loop?

**Scenario:** Summarise 400 customer interviews into five themes with quotes. Choose the pattern and describe the steps.
