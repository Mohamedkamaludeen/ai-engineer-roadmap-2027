# Multiple choice — Module 07: Generative AI and LLM Fundamentals

18 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/07-generative-ai-llms.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · From text to assistant*

Which training stage mainly teaches a model to follow requests instead of merely continuing text?

- **A.** Instruction tuning
- **B.** Quantisation
- **C.** Pretraining
- **D.** Tokenisation

## Question 2

*Intermediate · From text to assistant*

Why are output tokens usually slower and more expensive than input tokens?

- **A.** Output is generated one token at a time, while the prompt is processed in parallel
- **B.** Output requires retraining the model
- **C.** Input tokens are not processed by the model
- **D.** Output tokens pass through additional safety layers that input tokens do not need to go through

## Question 3

*Advanced · From text to assistant*

What does a reasoning model's hidden thinking usually mean for your application?

- **A.** A guarantee that the final answer is correct
- **B.** Extra tokens that add latency and cost and count towards output limits
- **C.** Free computation that does not affect billing
- **D.** A complete and faithful record of why the answer was produced, which can be used as an audit log

## Question 4

*Beginner · Controlling generation*

What does raising the temperature do?

- **A.** Makes the model generate faster
- **B.** Makes the model use more of its knowledge, so that answers are longer and contain more correct details
- **C.** Flattens the token distribution so that less likely tokens are chosen more often
- **D.** Increases the context window

## Question 5

*Intermediate · Controlling generation*

Token probabilities are 0.6, 0.25, 0.1 and 0.05. Which tokens can be sampled with top_p = 0.9?

- **A.** Only the first
- **B.** The first three
- **C.** The first two
- **D.** All four

## Question 6

*Advanced · Controlling generation*

A team sets temperature to 0 and writes tests that compare the complete output text. The tests fail occasionally. Why?

- **A.** Temperature 0 chooses random tokens
- **B.** Determinism is not guaranteed, because batching, floating-point order and model updates change results
- **C.** Temperature 0 is the same as 1 in all APIs
- **D.** The tokeniser splits the same text differently between requests, so the model receives different inputs

## Question 7

*Intermediate · Controlling generation*

A chat application fails with context-length errors after long conversations. Which approach is best?

- **A.** Always send the whole history, and switch to a model with a larger window as soon as an error occurs
- **B.** Reserve output space, keep recent turns, and summarise older ones into a compact state
- **C.** Delete random messages until it fits
- **D.** Remove the system prompt to make room

## Question 8

*Beginner · Embeddings and semantic similarity*

You switch to a better embedding model but keep the stored vectors. What happens?

- **A.** The database converts the vectors automatically
- **B.** Results improve at once for new queries, and old documents adapt the next time they are read
- **C.** Search results become meaningless until all documents are re-embedded
- **D.** Only documents longer than 512 tokens are affected

## Question 9

*Intermediate · Embeddings and semantic similarity*

Semantic search for error code "E-4412" returns articles about other codes. Why?

- **A.** The similarity threshold is too low, so the index returns articles that share only the letter "E"
- **B.** Embeddings capture general meaning and often fail to separate similar-looking identifiers
- **C.** Cosine similarity cannot be used for text
- **D.** The vectors were stored with too many dimensions

## Question 10

*Beginner · Limitations*

What is the best description of a hallucination?

- **A.** A response that is too long
- **B.** Fluent content that is not supported by facts or by the provided source
- **C.** A network error from the API
- **D.** A refusal to answer a question although the model has the necessary knowledge

## Question 11

*Intermediate · Limitations*

Which measures reduce the harm of hallucinations in a support assistant? (Select all that apply)

- **A.** Increase max output tokens
- **B.** Provide relevant source text and require citations that code verifies
- **C.** Allow and test the answer "I could not find this"
- **D.** Ask the model to be very confident

## Question 12

*Advanced · Limitations*

A user writes "I think the limit is 50 MB, right?" and the model agrees, although the document says 20 MB. Which weakness is this?

- **A.** A tokenisation error
- **B.** Context overflow: the document was no longer visible to the model
- **C.** Quantisation loss
- **D.** Sycophancy: the tendency to agree with the user's claim

## Question 13

*Beginner · Choosing and hosting models*

Which question should come first when choosing a model?

- **A.** Which model has the longest context window and the best result on public leaderboards?
- **B.** Which model is trending this week?
- **C.** What quality, latency, cost and data constraints does the task have?
- **D.** Which model has the most parameters?

## Question 14

*Intermediate · Choosing and hosting models*

Roughly how much memory do the weights of a 70-billion-parameter model need at 4 bits per parameter?

- **A.** 70 GB
- **B.** 140 GB
- **C.** 17.5 GB
- **D.** 35 GB

## Question 15

*Advanced · Choosing and hosting models*

When does self-hosting an open model usually make financial sense?

- **A.** Whenever open weights reach the quality of commercial models, because then only electricity costs remain
- **B.** Only when the model is larger than 100 billion parameters
- **C.** For a prototype with ten users
- **D.** With high, steady volume that keeps GPUs busy, plus a team that can operate them

## Question 16

*Intermediate · Choosing and hosting models*

Average latency is 1.2 s and p95 is 9 s. Which investigation is the most promising?

- **A.** Compare slow and normal requests by input length, output length, retries and queue time
- **B.** Increase the temperature
- **C.** Report the average to stakeholders, since it meets the target, and watch whether the p95 value improves by itself
- **D.** Switch the programming language

## Question 17

*Advanced · Choosing and hosting models*

Model A costs 0.002 per call with 60% task success, and model B costs 0.003 with 95%. Failures are retried once, and after that a person handles the task for 1.00. Which is cheaper per task?

- **A.** B
- **B.** They are equal
- **C.** It cannot be computed
- **D.** A, because each call is cheaper

## Question 18

*Intermediate · Choosing and hosting models*

What does "open weights" guarantee?

- **A.** That the model is free of bias
- **B.** That you can obtain and run the parameters under the licence's conditions
- **C.** That you may use, change and sell the model in any commercial product without conditions
- **D.** That the training data is public
