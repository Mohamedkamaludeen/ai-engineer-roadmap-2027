# Answer key — Module 10: AI Frameworks and Ecosystem

## Question 1: B

*What is the best reason to adopt an AI framework?*

Write down the problem first. If you cannot, you do not need the framework yet.

- **A** is wrong. That may help a little, but it does not show that the system needs it.
- **B** is correct. The benefit can be stated and compared with its cost.
- **C** is wrong. No framework does this.
- **D** is wrong. Popularity does not show that it fits.

## Question 2: A

*A framework upgrade changes answer quality, although your code and model are the same. What is a plausible cause?*

Pin versions, log the final requests and run the evaluation set on each upgrade.

- **A** is correct. These hidden defaults are part of your system's behaviour.
- **B** is wrong. Defaults, prompts and parsing can all change.
- **C** is wrong. Drivers do not alter knowledge.
- **D** is wrong. Client versions do not influence the provider's weights.

## Question 3: A

*What does a chat template do?*

A wrong template often gives rambling or repetitive output without an error message.

- **A** is correct. It includes role markers and special tokens.
- **B** is wrong. It performs no encryption.
- **C** is wrong. It is unrelated to the user interface.
- **D** is wrong. It formats messages and does not create data.

## Question 4: D

*Why can Hugging Face Datasets handle a 200 GB dataset on a machine with 16 GB of memory?*

Be careful with operations that create Python lists from complete columns, because they load everything.

- **A** is wrong. No data is dropped.
- **B** is wrong. GPU memory is even smaller.
- **C** is wrong. Compression is not the mechanism.
- **D** is correct. Only the needed pages are loaded.

## Question 5: B

*What is the central concept of LangGraph?*

Explicit state makes it possible to save, inspect, resume and test a workflow.

- **A** is wrong. It calls models and is not one.
- **B** is correct. Edges define what runs next, including loops.
- **C** is wrong. It orchestrates workflows and is not a graph database.
- **D** is wrong. It concerns execution.

## Question 6: A

*A workflow must wait up to two days for a manager's approval and then continue. Which feature matters most?*

A workflow engine such as Temporal solves the same problem. Choose by what you already operate.

- **A** is correct. State survives restarts and waiting costs no running process.
- **B** is wrong. Parallelism does not help with waiting.
- **C** is wrong. Connections do not survive days, restarts or deployments.
- **D** is wrong. It does not preserve program state.

## Question 7: B

*You debug a wrong answer in a framework chain with five nested abstractions. What is the most effective first step?*

If a framework makes the raw request hard to see, count that as a serious cost.

- **A** is wrong. It does not show what was sent.
- **B** is correct. It shows the real prompt, context and output.
- **C** is wrong. The model call is in question.
- **D** is wrong. You do not yet know the cause, and the rewrite may hide it.

## Question 8: D

*For which situation is a framework such as LlamaIndex most helpful?*

Even then, check the extraction quality on your own files.

- **A** is wrong. A direct API call is simpler.
- **B** is wrong. It needs a serving engine.
- **C** is wrong. This is the job of PyTorch.
- **D** is correct. Connectors and retrieval abstractions are its focus.

## Question 9: B

*What does "OpenAI-compatible API" usually mean?*

Compatibility reduces code changes but does not replace tests for tools, schemas, streaming and errors.

- **A** is wrong. Many projects implement the format.
- **B** is correct. The base address and model name change.
- **C** is wrong. Format says nothing about quality.
- **D** is wrong. Support and semantics can differ.

## Question 10: A

*In the Anthropic Messages API, where does the system prompt go?*

Adapters must handle such differences: system prompt, content blocks, tool results and stop reasons.

- **A** is correct. This differs from many OpenAI-style requests.
- **B** is wrong. Many OpenAI-style APIs do this; the Messages API uses a separate field.
- **C** is wrong. The name only selects the model.
- **D** is wrong. Headers carry keys and versions.

## Question 11: D

*An LLM gateway proxy handles all model traffic. Which risk must be designed for first?*

Run several instances, protect keys, define behaviour if the gateway fails and monitor its added latency.

- **A** is wrong. It does not change tokenisation.
- **B** is wrong. Routing between several providers is its purpose.
- **C** is wrong. It needs strong authentication.
- **D** is correct. Availability and security requirements rise.

## Question 12: A

*For which use is Ollama the most natural choice?*

The same client code can later point to a production serving engine.

- **A** is correct. It is simple to install and run.
- **B** is wrong. It is an inference tool.
- **C** is wrong. Engines for high throughput are better suited.
- **D** is wrong. It can create them but is not a database.

## Question 13: D

*What is continuous batching?*

It greatly increases GPU utilisation when output lengths vary.

- **A** is wrong. The term describes serving.
- **B** is wrong. That is static batching.
- **C** is wrong. This is sampling or hedging.
- **D** is correct. Short answers do not wait for long ones.

## Question 14: A

*A vLLM server handles short prompts well but queues requests when prompts grow to 20,000 tokens. What is the most likely limit?*

Options: shorter prompts, prefix caching, more memory, a lower maximum length or a model with a smaller cache.

- **A** is correct. Fewer sequences fit at the same time.
- **B** is wrong. Requests are queued and not rejected, and bodies of this size are small.
- **C** is wrong. It is constant.
- **D** is wrong. Its cost is negligible.

## Question 15: A

*Why should a loaded model or API client be created once at application start?*

Use the lifespan mechanism and close resources cleanly at shutdown.

- **A** is correct. Loading and handshakes are expensive.
- **B** is wrong. The model is stateless between calls; history is sent again.
- **C** is wrong. It has no effect on them.
- **D** is wrong. It does not.

## Question 16: D

*A FastAPI background task generates a 5-minute report after the response was sent. What can go wrong?*

Use a durable queue with workers for work that must not be lost.

- **A** is wrong. There is no such limit.
- **B** is wrong. The response is sent first.
- **C** is wrong. Other processes are unaffected.
- **D** is correct. Background tasks live only in the process.

## Question 17: C

*Which pairing of platform and main purpose is correct?*

Learn the categories: model access, training and hosting, search, guardrails, evaluation and agents.

- **A** is wrong. It is not a database.
- **B** is wrong. It is Google Cloud's AI platform.
- **C** is correct. It offers models plus features such as guardrails and knowledge bases.
- **D** is wrong. It is a platform to build and manage AI applications.

## Question 18: D

*A company builds all agents with a cloud provider's visual builder. Which part will be hardest to move later?*

Keep prompts, tools, evaluation data and business logic in your repository, and use the platform for execution.

- **A** is wrong. They can be exported.
- **B** is wrong. Text can be copied, though it needs testing.
- **C** is wrong. They are plain data.
- **D** is correct. They cannot run elsewhere without being rebuilt.

## Question 19: D

*Why link LLM traces with ordinary application tracing?*

Decide early which prompt content may be stored, for how long, and who may see it.

- **A** is wrong. It is optional.
- **B** is wrong. You must configure redaction.
- **C** is wrong. Tracing only observes.
- **D** is correct. The slow or wrong step may lie outside the model.
