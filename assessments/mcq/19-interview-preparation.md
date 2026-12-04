# Multiple choice — Module 19: AI Engineer Interview and Career Preparation

18 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/19-interview-preparation.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Understanding the process*

A job description for an "AI Engineer" mentions RAG, agents, evaluation, TypeScript and Python, but no model training. What should you emphasise?

- **A.** Projects that show reliable applications with existing models
- **B.** Training a neural network from scratch
- **C.** All technologies from your career in a complete list, so that the company can choose what it needs
- **D.** Your knowledge of CUDA kernels

## Question 2

*Intermediate · Understanding the process*

A company's rules for a take-home task do not mention AI assistants. What is the best approach?

- **A.** Ask, or state openly how you used them, and be able to explain every line
- **B.** Submit the first generated answer
- **C.** Use them as you like, because everything that is not forbidden in the task description is allowed
- **D.** Refuse the task

## Question 3

*Beginner · Coding interviews*

What should you do first when you receive a coding problem?

- **A.** Optimise for the largest possible input
- **B.** Restate it, ask about input, size and edge cases, and give an example
- **C.** Write the first version quickly, so that there is enough time left for improvements
- **D.** Ask for the solution

## Question 4

*Intermediate · Coding interviews*

You need the 50 most similar of 10 million scores that arrive as a stream. Which approach is the best?

- **A.** A nested loop
- **B.** Store all and sort
- **C.** A min-heap of size 50
- **D.** A dictionary of all scores

## Question 5

*Intermediate · Coding interviews*

Tasks of a data pipeline depend on each other. Which algorithm gives a valid order and finds circular dependencies?

- **A.** Topological sorting
- **B.** Breadth-first search from the first task
- **C.** Sliding window
- **D.** Edit distance

## Question 6

*Advanced · Coding interviews*

Which query returns, for each user, the event before the current one, so that you can calculate gaps between events?

- **A.** MAX(event_time) OVER (PARTITION BY user_id), and subtract it from the current event time
- **B.** LAG(event_time) OVER (PARTITION BY user_id ORDER BY event_time)
- **C.** SELECT DISTINCT event_time
- **D.** ORDER BY event_time LIMIT 1

## Question 7

*Intermediate · Coding interviews*

A LEFT JOIN is followed by WHERE orders.status = 'paid'. Why do users without orders disappear?

- **A.** The database has a bug
- **B.** LEFT JOIN never returns NULL
- **C.** The condition is false for NULL, so the join behaves like an inner join
- **D.** A LEFT JOIN removes rows without a partner before the WHERE clause is executed

## Question 8

*Beginner · Theory interviews*

An interviewer asks: "What is overfitting?" Which answer is best structured?

- **A.** "I always use dropout"
- **B.** "It is when the model is bad"
- **C.** One-sentence definition, how you notice it, and two remedies with an example from your work
- **D.** A complete explanation of statistical learning theory, including the formulas for bias and variance and their history

## Question 9

*Intermediate · Theory interviews*

You are asked for the number of parameters of a linear layer from 768 to 3072 with bias. Which answer is correct?

- **A.** About 2.36 million
- **B.** 768
- **C.** About 23 million
- **D.** About 3,840

## Question 10

*Advanced · Theory interviews*

An A/B test with 200 users per group shows 10% against 13% conversion. What is the best statement?

- **A.** The test is useless because 13 is an odd number
- **B.** The new version is 30% better, and the larger number of conversions confirms the trend clearly
- **C.** The old version is better
- **D.** The result is compatible with chance, because the standard error of the difference is about 3 points

## Question 11

*Advanced · LLM system interviews*

"Your RAG system answers incorrectly. What do you do?" Which answer shows the most experience?

- **A.** Increase top-k to 100
- **B.** Rewrite the prompt until it works
- **C.** Test three stronger models, and choose the one that answers the reported questions correctly
- **D.** Check a traced example stage by stage, classify failures, and fix the most frequent cause with a measurement

## Question 12

*Intermediate · LLM system interviews*

The interviewer asks why you used an agent in your project, although the steps were always the same. What is the best reaction?

- **A.** Change the subject
- **B.** Say that the framework required it
- **C.** Explain that agents are the future of software and that the project will need one sooner or later
- **D.** Admit that a workflow would be simpler today and explain what you learned

## Question 13

*Intermediate · LLM system interviews*

What do you answer if you do not know a specific tool that is mentioned?

- **A.** Say so, explain the problem it probably solves, and compare it with something you know
- **B.** Say "no" and wait
- **C.** Say that you could learn it within a week, because all of these tools are very similar
- **D.** Pretend to know it

## Question 14

*Beginner · Design and incident interviews*

What is the first action in an incident where the assistant shows wrong prices to customers?

- **A.** Wait for more evidence for a day
- **B.** Write the final report
- **C.** Find the exact cause, so that the fix is right the first time
- **D.** Limit the damage, for example switch off the price answers

## Question 15

*Advanced · Design and incident interviews*

In a design interview, you have 45 minutes and have spent 25 on the vector database. What happened?

- **A.** The interviewer should have stopped you
- **B.** Vector databases must never be discussed
- **C.** It is a good strategy, because deep knowledge in one area is the best signal for seniority in a design interview
- **D.** Poor time management: evaluation, failure behaviour and the rest are missing

## Question 16

*Beginner · Presenting yourself*

Which resume statement is the strongest?

- **A.** "Worked with many AI tools"
- **B.** "Responsible for AI"
- **C.** "Experienced AI expert with deep knowledge of RAG, agents, LLMs, vector databases and MLOps"
- **D.** "Cut p95 latency of a RAG API from 6.1 s to 2.4 s by prefix caching and parallel retrieval"

## Question 17

*Intermediate · Presenting yourself*

You built a project with a tutorial and changed little. How should you present it?

- **A.** As your own project, because the code in the repository was typed by you and runs correctly
- **B.** With the tutorial's text as your explanation
- **C.** As a commercial product with customers
- **D.** As an exercise, or extend it with your own data, evaluation and decisions first

## Question 18

*Advanced · Presenting yourself*

"Tell me about a conflict." Which answer shows seniority?

- **A.** "I never have conflicts"
- **B.** You explain both views, how you found a decision with data or a test, and what you changed in your behaviour
- **C.** "The other person was incompetent"
- **D.** You explain that you informed your manager early, who then made a good decision that everyone accepted
