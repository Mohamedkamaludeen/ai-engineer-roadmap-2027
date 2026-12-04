# Multiple choice — Module 18: AI System Design and Architecture

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/18-ai-system-design.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Requirements and framing*

Which requirement for an AI assistant is measurable?

- **A.** "The answers should be of the same quality as those of our best employees in the support team"
- **B.** "At least 90% of 200 reference questions answered correctly, judged by two experts"
- **C.** "Answers must be good enough"
- **D.** "The assistant should be smart"

## Question 2

*Intermediate · Requirements and framing*

A stakeholder demands 100% correct answers from an LLM feature. What is the most useful response?

- **A.** Cancel the project
- **B.** Agree, and reach the goal with a larger model, a second checking model and a longer development time
- **C.** Discuss the cost of errors and design where exactness comes from code, checks or people
- **D.** Set the temperature to 0

## Question 3

*Intermediate · Requirements and framing*

Which fact should influence the architecture most at the beginning?

- **A.** Wrong answers may cause medical harm
- **B.** Two teams prefer different agent frameworks
- **C.** The logo is blue
- **D.** The competitor uses agents

## Question 4

*Beginner · Estimation*

2 million questions per month use 3,000 input and 400 output tokens at 0.50 and 2.00 per million. What is the monthly token cost?

- **A.** 7,000
- **B.** 4,600
- **C.** 1,600
- **D.** 460

## Question 5

*Intermediate · Estimation*

30 requests per second arrive, and each takes 4 seconds on a server that handles 20 sequences at once. How many servers do you need at 75% target utilisation, without spares?

- **A.** 6
- **B.** 8
- **C.** 2
- **D.** 30

## Question 6

*Advanced · Estimation*

Your design calls 10 independent services in parallel, each with p99 = 1 s and a typical 100 ms. What fraction of requests will wait for at least one slow call?

- **A.** 1%
- **B.** 0.1%
- **C.** 50%
- **D.** About 10%

## Question 7

*Intermediate · Estimation*

Which measure usually reduces time to first token most in a RAG system with a 12,000-token prompt?

- **A.** More replicas at low load
- **B.** A longer client timeout
- **C.** A lower maximum output length, so that the model finishes its answer earlier
- **D.** Fewer context tokens and caching of the stable prefix

## Question 8

*Beginner · Core architectures*

Why should ingestion and question answering be separate paths?

- **A.** Two paths make it possible to ignore permissions during ingestion and check them only for answers
- **B.** They need different programming languages
- **C.** Databases allow only one path
- **D.** They have different load, latency and failure behaviour

## Question 9

*Advanced · Core architectures*

An employee loses access to a project at 10:00. At 14:00 the assistant still quotes its documents. Which design decision is responsible?

- **A.** The model has a long memory
- **B.** Permissions are copied into the index and synchronised only once a day
- **C.** The embedding dimension is too high
- **D.** The model still remembers the documents from the questions that were asked before 10:00

## Question 10

*Intermediate · Core architectures*

What is the main reason for a durable workflow instead of one long HTTP request for an agent that runs 20 minutes?

- **A.** State survives failures, deployments and waiting for people
- **B.** Agents are forbidden in web servers
- **C.** Durable workflows use fewer tokens, because finished steps are removed from the prompt
- **D.** HTTP cannot transmit JSON

## Question 11

*Intermediate · Core architectures*

Why should a tool gateway check an agent's action even though the prompt contains the rules?

- **A.** The gateway makes it possible to remove authentication from the internal tools
- **B.** Prompts influence probability, while code enforces limits
- **C.** The gateway makes the model more creative
- **D.** Prompts are not stored

## Question 12

*Beginner · Quality attributes*

Four required services each have 99.9% availability. What is the approximate availability of the whole chain?

- **A.** 96%
- **B.** 99.99%
- **C.** 99.6%
- **D.** 99.9%

## Question 13

*Intermediate · Quality attributes*

A semantic cache is shared by all tenants to save cost. What is the most serious design problem?

- **A.** It makes answers slower
- **B.** The hit rate falls, because tenants use different words for the same question, and the cache must grow
- **C.** Answers with one tenant's data can be returned to another
- **D.** The cache uses memory

## Question 14

*Advanced · Quality attributes*

2,000 small tenants and 3 banks use the same product. Which isolation strategy is the most reasonable?

- **A.** A separate cluster for each tenant, because it is the only way to fulfil the banks' requirements with one code base
- **B.** Only the banks may use AI
- **C.** One shared index without filters
- **D.** Shared infrastructure with enforced tenant filters for the small ones and dedicated stores and keys for the banks

## Question 15

*Intermediate · Quality attributes*

One tenant's batch job uses the entire model quota and others get errors. Which mechanism is missing?

- **A.** A larger total quota for the whole platform
- **B.** More chunks per answer
- **C.** Quotas and fair scheduling per tenant
- **D.** A second logo

## Question 16

*Beginner · Evaluation and operations by design*

When should evaluation appear in the architecture?

- **A.** After the pilot, when real users have shown which quality they expect
- **B.** In the first version, with dataset, runner and decision rule
- **C.** Never, because users give feedback
- **D.** Only if there is money left at the end

## Question 17

*Advanced · Evaluation and operations by design*

Two designs meet the quality target. A costs 9,000 per month and can be built in 3 weeks; B costs 4,000 and needs 4 months and GPU operation. Which argument is the most convincing for A?

- **A.** A uses a more famous model
- **B.** A delivers value 3 months earlier and keeps the option to move to B when volume justifies it
- **C.** B is impossible
- **D.** B saves 5,000 per month, so it will always be the better decision after a sufficiently long time

## Question 18

*Intermediate · Interview scenarios*

What should you do first in an AI system design interview?

- **A.** Clarify goal, users, constraints and cost of errors
- **B.** Name your favourite model
- **C.** Draw the main components, so that the interviewer sees that you know the usual architecture
- **D.** Write code

## Question 19

*Advanced · Interview scenarios*

The interviewer says: "Now traffic is 100 times higher." What shows senior judgement?

- **A.** Say that the cloud scales automatically
- **B.** Refuse, because requirements may not change
- **C.** Present a second architecture for very large systems that uses a service mesh, several regions and your own GPUs
- **D.** Identify which component breaks first, with numbers, and change only what is necessary
