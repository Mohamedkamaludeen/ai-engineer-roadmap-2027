# Multiple choice — Module 13: AI Evaluation and Quality Engineering

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/13-ai-evaluation.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Thinking in evaluations*

Which part of an LLM application should still be tested with exact equality?

- **A.** The tone of an answer
- **B.** The summary that the model generates at temperature 0 for a fixed document
- **C.** The function that assembles the prompt from given inputs
- **D.** The creativity of slogans

## Question 2

*Intermediate · Thinking in evaluations*

What is the best first step when building an evaluation for an existing assistant?

- **A.** Ask the model to rate itself
- **B.** Read a sample of real outputs and classify the failures
- **C.** Run a public benchmark
- **D.** Install an evaluation framework and switch on all metrics

## Question 3

*Beginner · Datasets and ground truth*

What is a golden dataset?

- **A.** A list of the model's best answers
- **B.** A curated, versioned set of inputs with trusted expected results or criteria
- **C.** The largest available collection of production logs with all inputs and outputs
- **D.** The data used to train the model

## Question 4

*Intermediate · Datasets and ground truth*

Two annotators agree on 90% of labels, but 88% of all cases are "good". What does kappa tell you that raw agreement does not?

- **A.** The number of annotators needed
- **B.** The accuracy of the model
- **C.** Which of the two annotators is more often right
- **D.** How much agreement exceeds what chance would give

## Question 5

*Advanced · Datasets and ground truth*

Your evaluation set consists of 200 cases from launch month. A year later scores are stable, but complaints rise. What is the most likely reason?

- **A.** 200 cases are always too many
- **B.** The judge model has been updated and is now more generous than in the launch month
- **C.** Real usage has changed and the set no longer represents it
- **D.** The model has forgotten the cases

## Question 6

*Beginner · Metrics*

An extraction feature returns "€1,200.00" and the expected value is 1200. Which metric is appropriate?

- **A.** Length comparison
- **B.** BLEU
- **C.** Numeric comparison after normalisation, with a tolerance
- **D.** Exact string match, because the format of amounts must always be identical

## Question 7

*Intermediate · Metrics*

Context recall is low, and faithfulness is high. What should you improve?

- **A.** Retrieval, because needed evidence is missing from the context
- **B.** The user interface
- **C.** The temperature
- **D.** The instruction to use only the sources, because the model adds its own knowledge

## Question 8

*Intermediate · Metrics*

What does faithfulness measure in a RAG system?

- **A.** The share of claims in the answer that the provided context supports
- **B.** Whether the user was satisfied
- **C.** Whether the statements in the answer are true according to experts in the field
- **D.** How fast the answer was generated

## Question 9

*Advanced · Metrics*

An answer "I could not find this in the documents" is given for an answerable question. Which metric reveals this problem while faithfulness is perfect?

- **A.** Toxicity
- **B.** Token count
- **C.** Context precision, because it measures if the retrieved passages were relevant to the question
- **D.** Abstention accuracy or answer correctness on answerable questions

## Question 10

*Beginner · Human and model judges*

What is position bias in an LLM judge?

- **A.** A preference for answers about geography
- **B.** A tendency to prefer an answer because of its place in the comparison
- **C.** The position of the judge in the organisation
- **D.** A preference for answers that mention their most important point first

## Question 11

*Intermediate · Human and model judges*

A judge agrees with people in 92% of cases. 90% of the outputs are good. The judge finds only 30% of the bad outputs. What follows?

- **A.** The judge is good enough, because two people also rarely agree in more than 92% of cases
- **B.** The people should adapt to the judge
- **C.** The sample contained too many bad outputs
- **D.** The judge is unsuitable for detecting failures despite high agreement

## Question 12

*Advanced · Human and model judges*

Model X is judged by model X and wins against model Y. Before trusting the result you should:

- **A.** Remove Y's best answers
- **B.** Repeat the comparison with more cases, because a larger sample removes the bias of the judge
- **C.** Publish the result, because the model knows itself best
- **D.** Check for self-preference by using another judge and a human-labelled sample

## Question 13

*Beginner · Comparing and gating*

Why should release thresholds be defined before the evaluation run?

- **A.** To prevent adjusting the criterion to the result
- **B.** To make the run faster
- **C.** To reduce the number of cases
- **D.** Because evaluation tools need the value as an input before they can start the run

## Question 14

*Intermediate · Comparing and gating*

A test case passes in 7 of 10 runs. What should the CI do with it?

- **A.** Run it several times, compare the rate with a threshold and investigate the instability
- **B.** Delete it as flaky
- **C.** Repeat it until it passes, and store the number of attempts in the log for later analysis
- **D.** Count it as passed

## Question 15

*Advanced · Comparing and gating*

A new prompt improves the average from 81% to 84% on 300 cases. In the slice "refund disputes" (n = 25) it falls from 92% to 72%. What do you do?

- **A.** Ignore it, because 25 cases are too few for any statement, and the overall improvement is based on 300
- **B.** Release, because the average counts
- **C.** Investigate this slice before release, because the risk is high even though the sample is small
- **D.** Remove the slice from the set

## Question 16

*Intermediate · Comparing and gating*

Why is a high score on a well-known public benchmark weak evidence for your product?

- **A.** Public benchmarks are always wrong
- **B.** Scores of different models on the same benchmark cannot be compared with each other
- **C.** The tasks may differ from yours and may have been in the training data
- **D.** Benchmarks measure only speed

## Question 17

*Beginner · Continuous evaluation*

What is the purpose of sampling production traffic for evaluation?

- **A.** To increase the number of requests
- **B.** To replace the offline evaluation as soon as enough traffic is available
- **C.** To train the model automatically without review
- **D.** To see how the system performs on real, current inputs

## Question 18

*Intermediate · Continuous evaluation*

A feedback button shows 96% thumbs up from 1.5% of users. What can you conclude?

- **A.** About 96% of all answers are correct, with a small uncertainty because of the sample size
- **B.** Very little about overall quality, because the voters are few and self-selected
- **C.** The feature needs no more evaluation
- **D.** The remaining 98.5% were unhappy

## Question 19

*Advanced · Continuous evaluation*

Nightly evaluation costs 400 per run because a large judge scores 5,000 outputs. Which change reduces the cost with the least loss of information?

- **A.** Judge only the cases that passed yesterday
- **B.** Replace the judge with the smallest available model, because the trend over time is all that matters
- **C.** Cache unchanged outputs, use code checks first, and judge a stratified sample
- **D.** Switch off the evaluation
