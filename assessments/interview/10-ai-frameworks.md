# Interview questions — Module 10: AI Frameworks and Ecosystem

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/10-ai-frameworks.md`

## 1. How do you decide whether to use an AI framework or write it yourself?

*Beginner · The landscape by layer*

**Follow-up questions**

- What would make you remove it?
- How do you handle breaking changes?
- What do you never delegate to a framework?

**Scenario:** A new teammate wants to rewrite your 300-line service with a popular framework. How do you guide the discussion?

## 2. Explain LangChain versus LangGraph.

*Intermediate · Orchestration frameworks*

**Follow-up questions**

- What is a reducer?
- Where do you store checkpoints?
- How do you test a node?

**Scenario:** An agent run crashed after step 7 of 9 and had already sent an email in step 5. How do graph design and checkpoints prevent a second email?

## 3. What are the pitfalls of "OpenAI-compatible" endpoints?

*Intermediate · Model access*

**Follow-up questions**

- How do you handle provider-specific features?
- What about token counting?
- Where do you keep model capabilities?

**Scenario:** After switching to a compatible server, tool calls arrive as plain text in the answer. What do you check?

## 4. Compare Ollama, vLLM and a hosted API.

*Intermediate · Running open models*

**Follow-up questions**

- What metrics do you take for a comparison?
- When does privacy decide?
- How do you plan GPU capacity?

**Scenario:** A demo on Ollama was convincing, and management wants it for 800 employees next week. What do you say?

## 5. Why are FastAPI and Pydantic so common in AI services?

*Beginner · Service frameworks*

**Follow-up questions**

- When do you use plain def endpoints?
- How do you stream?
- What replaces background tasks?

**Scenario:** Your service must support a Java team that expects an OpenAPI contract. What do you provide?

## 6. Your company uses Azure, but the best model for your task is on another platform. How do you proceed?

*Advanced · Cloud AI platforms*

**Follow-up questions**

- Who must approve?
- What does the fallback look like?
- How do you keep this reversible?

**Scenario:** The difference is 4 points in accuracy on a process that costs 300,000 a year in manual work. Make the argument.

## 7. What do you check when you load a model with Transformers for the first time?

*Intermediate · Hugging Face libraries*

**Follow-up questions**

- How do you pin everything?
- What is trust_remote_code?
- Why is Transformers not your serving engine?

**Scenario:** A colleague reports that "the model is bad" after a quick local test. What do you ask them to show?

## 8. Design an internal LLM gateway for 30 teams.

*Advanced · Model access*

**Follow-up questions**

- Build or adopt?
- How do you roll out a model deprecation?
- How do you stop one team from using the whole quota?

**Scenario:** One team's agent loop used 40% of the monthly budget in a night. Which controls were missing?

## 9. How do you observe an LLM application?

*Intermediate · Cloud AI platforms*

**Follow-up questions**

- What do you alert on?
- How do you sample?
- How do you connect feedback to a trace?

**Scenario:** Users say that the assistant was "strange yesterday afternoon". How do you investigate?

## 10. How would you migrate away from a framework that no longer fits?

*Advanced · Orchestration frameworks*

**Follow-up questions**

- How do you deal with running workflows?
- Which tests do you need first?
- How do you prevent this next time?

**Scenario:** A critical security update is only available in a major version that breaks all your chains. What is the plan for this week?
