# Multiple choice — Module 10: AI Frameworks and Ecosystem

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/10-ai-frameworks.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · The landscape by layer*

What is the best reason to adopt an AI framework?

- **A.** Many job advertisements mention it, so using it makes hiring new engineers easier
- **B.** It removes work you would otherwise have to write, test and maintain
- **C.** It makes evaluation unnecessary
- **D.** It has the most stars

## Question 2

*Intermediate · The landscape by layer*

A framework upgrade changes answer quality, although your code and model are the same. What is a plausible cause?

- **A.** The framework's built-in prompt or splitting default changed
- **B.** Upgrades can never influence output
- **C.** The GPU driver changed the model's knowledge
- **D.** The model provider changes weights whenever a client library is updated

## Question 3

*Beginner · Hugging Face libraries*

What does a chat template do?

- **A.** Converts role-based messages into the exact token format the model was trained on
- **B.** Encrypts messages
- **C.** Styles the chat window in the browser
- **D.** Generates example conversations in the right style, which are then used for fine-tuning

## Question 4

*Intermediate · Hugging Face libraries*

Why can Hugging Face Datasets handle a 200 GB dataset on a machine with 16 GB of memory?

- **A.** It deletes rows that do not fit
- **B.** It always keeps all data on the GPU
- **C.** It compresses the dataset so strongly that the complete table fits into memory
- **D.** Data is stored in Arrow files that are memory-mapped or streamed

## Question 5

*Beginner · Orchestration frameworks*

What is the central concept of LangGraph?

- **A.** A model that understands graphs
- **B.** A graph of steps that read and update a shared, typed state
- **C.** A database that stores facts as nodes and relations for retrieval
- **D.** A library for drawing charts

## Question 6

*Intermediate · Orchestration frameworks*

A workflow must wait up to two days for a manager's approval and then continue. Which feature matters most?

- **A.** Durable checkpoints with interrupt and resume
- **B.** More parallel nodes
- **C.** A long HTTP timeout and an automatic retry
- **D.** A larger context window

## Question 7

*Advanced · Orchestration frameworks*

You debug a wrong answer in a framework chain with five nested abstractions. What is the most effective first step?

- **A.** Read the framework's marketing page
- **B.** Capture the raw request and response of the model call
- **C.** Increase the log level of the database
- **D.** Replace the chain with your own code, and see if the error disappears

## Question 8

*Intermediate · Orchestration frameworks*

For which situation is a framework such as LlamaIndex most helpful?

- **A.** Calling one model once with a fixed prompt
- **B.** Serving a large open model to thousands of users with high throughput and low latency
- **C.** Training a CNN
- **D.** Combining many document sources and index types in a document-heavy application

## Question 9

*Beginner · Model access*

What does "OpenAI-compatible API" usually mean?

- **A.** The server is operated by OpenAI
- **B.** The server accepts a similar request and response format, so existing clients can connect
- **C.** The model has the same quality as OpenAI's models
- **D.** The server behaves identically for all parameters, tools and limits, so that no further tests are needed

## Question 10

*Intermediate · Model access*

In the Anthropic Messages API, where does the system prompt go?

- **A.** In a separate top-level system field, not as a message with the role "system"
- **B.** As the first entry in the messages list with the role "system", the same as in most other chat APIs
- **C.** In the model name
- **D.** In the HTTP header

## Question 11

*Advanced · Model access*

An LLM gateway proxy handles all model traffic. Which risk must be designed for first?

- **A.** It makes tokens longer
- **B.** It can only forward requests to one provider at a time, which prevents any fallback
- **C.** It removes the need for authentication
- **D.** It becomes a single point of failure and holds all provider keys

## Question 12

*Beginner · Running open models*

For which use is Ollama the most natural choice?

- **A.** Local development and demos with small open models
- **B.** Training a foundation model
- **C.** Serving an application with thousands of concurrent users
- **D.** Storing embeddings

## Question 13

*Intermediate · Running open models*

What is continuous batching?

- **A.** Batching only during training
- **B.** Waiting until a fixed number of requests has arrived and then processing them together
- **C.** Running the same request several times
- **D.** Requests join and leave the running batch at each generation step

## Question 14

*Advanced · Running open models*

A vLLM server handles short prompts well but queues requests when prompts grow to 20,000 tokens. What is the most likely limit?

- **A.** KV cache memory, which grows with tokens per sequence
- **B.** The HTTP server, which limits the size of request bodies
- **C.** The size of the tokeniser file
- **D.** The JSON parser

## Question 15

*Intermediate · Service frameworks*

Why should a loaded model or API client be created once at application start?

- **A.** To reuse weights and connections and avoid a large delay in each request
- **B.** To keep a conversation's earlier messages inside the model between two requests
- **C.** To reduce output tokens
- **D.** Because FastAPI forbids objects in functions

## Question 16

*Advanced · Service frameworks*

A FastAPI background task generates a 5-minute report after the response was sent. What can go wrong?

- **A.** FastAPI refuses tasks longer than one minute
- **B.** The response is delayed until the report is finished, so the client runs into a timeout
- **C.** The task blocks all other servers
- **D.** The task is lost if the process restarts, and there is no retry or status

## Question 17

*Beginner · Cloud AI platforms*

Which pairing of platform and main purpose is correct?

- **A.** Amazon Bedrock: a relational database
- **B.** Vertex AI: an email service
- **C.** Amazon Bedrock: access to several foundation models through one managed service
- **D.** Azure AI Foundry: a code editor for developing Windows applications together with AI models

## Question 18

*Advanced · Cloud AI platforms*

A company builds all agents with a cloud provider's visual builder. Which part will be hardest to move later?

- **A.** The documents that were uploaded to its object storage
- **B.** The text of the prompts
- **C.** The evaluation questions
- **D.** The proprietary workflow and agent definitions

## Question 19

*Intermediate · Cloud AI platforms*

Why link LLM traces with ordinary application tracing?

- **A.** It is required to call a model
- **B.** It removes personal data automatically
- **C.** It makes the model's answers reproducible, because the same trace id always leads to the same generated text
- **D.** It shows the model call in the context of the full request, including database, tools and queues
