# Interview questions — Module 07: Generative AI and LLM Fundamentals

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/07-generative-ai-llms.md`

## 1. Explain how an LLM is created, from raw data to a chat assistant.

*Beginner · From text to assistant*

**Follow-up questions**

- What is a base model good for?
- What does alignment not guarantee?
- Where does distillation fit?

**Scenario:** A stakeholder asks whether the model "learns" from customer chats. Give an accurate answer and list what must be checked in the contract.

## 2. Why do LLMs hallucinate, and what do you do about it?

*Beginner · Limitations*

**Follow-up questions**

- How do you measure hallucination?
- Does a lower temperature solve it?
- When is it acceptable?

**Scenario:** A legal assistant cited a case that does not exist. Describe the immediate and the structural response.

## 3. Explain temperature, top-k and top-p, and how you would set them.

*Intermediate · Controlling generation*

**Follow-up questions**

- Why is temperature 0 not fully deterministic?
- What is greedy decoding's weakness?
- When is beam search used?

**Scenario:** A product description generator repeats the same phrases for 10,000 products. What do you change besides temperature?

## 4. How do you choose a model for a new feature?

*Intermediate · Choosing and hosting models*

**Follow-up questions**

- How large is the first evaluation set?
- How do you handle deprecation?
- When do you route between models?

**Scenario:** Two weeks before launch, the provider announces that your pinned model will be retired in three months. What is your plan?

## 5. Estimate the infrastructure for serving an 8B model to 50 concurrent users.

*Intermediate · Choosing and hosting models*

**Follow-up questions**

- What does continuous batching change?
- What is the effect of longer prompts?
- Where do you add a queue?

**Scenario:** Finance asks for the monthly cost and the break-even compared with an API. Which numbers do you need?

## 6. A model offers a one-million-token context. Is RAG obsolete?

*Intermediate · Controlling generation*

**Follow-up questions**

- What is "lost in the middle"?
- How would you test it for your model?
- When would you skip retrieval?

**Scenario:** A team wants to delete its RAG pipeline after a demo with five documents. Which experiment do you run first?

## 7. What are embeddings, and how do they differ from what a chat model returns?

*Beginner · Embeddings and semantic similarity*

**Follow-up questions**

- How do you choose dimensions?
- What happens when the model changes?
- How do you set a similarity threshold?

**Scenario:** You need to find duplicate support tickets among two million. Sketch the solution and its cost.

## 8. What is quantisation, and how do you decide whether to use it?

*Advanced · Choosing and hosting models*

**Follow-up questions**

- Which parts are usually not quantised?
- Does it always increase speed?
- How does it relate to QLoRA?

**Scenario:** After moving to a 4-bit model, English quality is unchanged but Sinhala answers are worse. Explain and propose a solution.

## 9. When would you use a reasoning model, and what are the risks?

*Advanced · From text to assistant*

**Follow-up questions**

- How do you detect a hard case?
- What do you show users while they wait?
- How do you evaluate the benefit?

**Scenario:** Switching to a reasoning model increased accuracy by 2 points and cost by 9 times. How do you decide?

## 10. Explain latency and throughput for LLM serving to a product manager.

*Beginner · Choosing and hosting models*

**Follow-up questions**

- Why does streaming help?
- Which metric matters for a nightly batch job?
- How does prompt length influence each?

**Scenario:** Marketing expects ten times the traffic for one day. Give three options and their cost.
