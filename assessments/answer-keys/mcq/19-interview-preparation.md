# Answer key — Module 19: AI Engineer Interview and Career Preparation

## Question 1: A

*A job description for an "AI Engineer" mentions RAG, agents, evaluation, TypeScript and Python, but no model training. What should you emphasise?*

Use the description's problems as the order of your examples.

- **A** is correct. They match the described work.
- **B** is wrong. It is useful background and not the focus.
- **C** is wrong. It hides the relevant part.
- **D** is wrong. It is too far from the tasks.

## Question 2: A

*A company's rules for a take-home task do not mention AI assistants. What is the best approach?*

In the follow-up conversation, you will be asked about decisions and not about typing.

- **A** is correct. It is honest and shows responsible working.
- **B** is wrong. You cannot defend it.
- **C** is wrong. Trust suffers if it becomes known later and you cannot explain the code.
- **D** is wrong. It ends the process without need.

## Question 3: B

*What should you do first when you receive a coding problem?*

Two minutes of clarification often decide the quality of the next twenty.

- **A** is wrong. You do not know the requirements yet.
- **B** is correct. It prevents solving the wrong problem.
- **C** is wrong. You may solve the wrong problem.
- **D** is wrong. It shows no skill.

## Question 4: C

*You need the 50 most similar of 10 million scores that arrive as a stream. Which approach is the best?*

Mention the practical alternative too: a vector index or `heapq.nlargest`.

- **A** is wrong. It is quadratic.
- **B** is wrong. It needs 10 million entries in memory.
- **C** is correct. O(n log 50) time and constant memory.
- **D** is wrong. It does not give the order.

## Question 5: A

*Tasks of a data pipeline depend on each other. Which algorithm gives a valid order and finds circular dependencies?*

Connect algorithms with AI work: workflow graphs, pipelines and agent plans.

- **A** is correct. It orders a directed acyclic graph and detects cycles.
- **B** is wrong. It visits reachable tasks but guarantees neither a valid order nor cycle detection.
- **C** is wrong. It is for sequences.
- **D** is wrong. It compares strings.

## Question 6: B

*Which query returns, for each user, the event before the current one, so that you can calculate gaps between events?*

Sessions are then formed by marking gaps over a limit and building a running sum.

- **A** is wrong. It returns the latest event of the user, not the previous one.
- **B** is correct. It reads the preceding row of the same user.
- **C** is wrong. It loses the relation to the user.
- **D** is wrong. It returns one row for all.

## Question 7: C

*A LEFT JOIN is followed by WHERE orders.status = 'paid'. Why do users without orders disappear?*

This question is popular because the mistake is common in real reports.

- **A** is wrong. This is standard behaviour.
- **B** is wrong. It does for missing partners.
- **C** is correct. Put the condition into the ON clause.
- **D** is wrong. It keeps them and fills in NULL.

## Question 8: C

*An interviewer asks: "What is overfitting?" Which answer is best structured?*

Give the short version and offer depth.

- **A** is wrong. It names one remedy without understanding.
- **B** is wrong. It is imprecise.
- **C** is correct. It is short, complete and shows experience.
- **D** is wrong. It does not answer the question in time.

## Question 9: A

*You are asked for the number of parameters of a linear layer from 768 to 3072 with bias. Which answer is correct?*

Say the formula aloud before you calculate, so that a small arithmetic error does not matter.

- **A** is correct. 768 × 3072 + 3072 = 2,362,368.
- **B** is wrong. It is only the number of inputs.
- **C** is wrong. It is too high by a factor of ten.
- **D** is wrong. It adds the sizes.

## Question 10: D

*An A/B test with 200 users per group shows 10% against 13% conversion. What is the best statement?*

Then explain how you would determine the sample size before the next test.

- **A** is wrong. It is irrelevant.
- **B** is wrong. The evidence is too weak.
- **C** is wrong. The data does not show this.
- **D** is correct. More data is needed.

## Question 11: D

*"Your RAG system answers incorrectly. What do you do?" Which answer shows the most experience?*

Add a real example with numbers from your project.

- **A** is wrong. It is a guess with side effects.
- **B** is wrong. It has no diagnosis.
- **C** is wrong. It may not address the cause and overfits a few examples.
- **D** is correct. It is systematic.

## Question 12: D

*The interviewer asks why you used an agent in your project, although the steps were always the same. What is the best reaction?*

Review your own projects critically before the interview does it.

- **A** is wrong. It leaves the doubt.
- **B** is wrong. It gives responsibility away.
- **C** is wrong. It avoids the question and shows no reflection.
- **D** is correct. It shows judgement.

## Question 13: A

*What do you answer if you do not know a specific tool that is mentioned?*

Interviewers test reasoning more often than vocabulary.

- **A** is correct. It is honest and shows transfer.
- **B** is wrong. It wastes the chance.
- **C** is wrong. It may be true, but it shows no understanding of the problem.
- **D** is wrong. The next question reveals it.

## Question 14: D

*What is the first action in an incident where the assistant shows wrong prices to customers?*

Then inform, collect evidence and look for the last change.

- **A** is wrong. More customers are affected.
- **B** is wrong. It is too early.
- **C** is wrong. More customers are affected while you search.
- **D** is correct. Finding the cause comes after protection.

## Question 15: D

*In a design interview, you have 45 minutes and have spent 25 on the vector database. What happened?*

Announce your plan at the beginning, and check the clock at each transition.

- **A** is wrong. Managing time is your task.
- **B** is wrong. They can be, proportionately.
- **C** is wrong. Interviewers assess the whole.
- **D** is correct. The depth came at the cost of completeness.

## Question 16: D

*Which resume statement is the strongest?*

Use only numbers that you measured and can explain.

- **A** is wrong. It is vague.
- **B** is wrong. It describes no achievement.
- **C** is wrong. It contains no evidence.
- **D** is correct. It has action, result and method.

## Question 17: D

*You built a project with a tutorial and changed little. How should you present it?*

One project with real evaluation is worth more than ten copied demos.

- **A** is wrong. The decisions were not yours, and questions will show it.
- **B** is wrong. You cannot answer follow-up questions.
- **C** is wrong. It is false.
- **D** is correct. Originality is in your decisions.

## Question 18: B

*"Tell me about a conflict." Which answer shows seniority?*

End with the result and the state of the working relationship.

- **A** is wrong. It is not credible.
- **B** is correct. It shows respect, method and learning.
- **C** is wrong. It shows blame.
- **D** is wrong. It shows little ownership.
