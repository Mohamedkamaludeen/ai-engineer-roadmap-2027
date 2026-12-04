# Validation answers — Module 20: Portfolio and Capstone

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Portfolio strategy

### Selecting and scoping projects

1. *Explain:* What is a portfolio claim?

   **Expected:** One sentence that the project should prove, for example "I can build a permission-aware RAG system and measure where it fails". It decides scope and content of the README.

2. *Do:* Write claims for three flagship projects and check that they prove different abilities.

   **Expected:** The claims cover, for example, classical ML in production, trustworthy RAG, and a safe agent or an operated cloud system.

### Professional repositories

1. *Explain:* What should a reader understand in the first 30 seconds of your README?

   **Expected:** What problem it solves, for whom, the main result with a number, and how to try it.

2. *Do:* Let another person clone your repository and run it without help.

   **Expected:** They succeed in under 10 minutes, and each question they ask becomes an improvement.

## 2. Foundation projects

### Python and data projects

1. *Explain:* Why start the portfolio with a deterministic project?

   **Expected:** It shows clean Python, tests and data handling without hiding weaknesses behind a model.

2. *Do:* Compare the output of Project 01 with the provided expected files.

   **Expected:** The files are identical, and your own additional edge case is tested.

### Classical ML and deep learning projects

1. *Explain:* What turns a churn model into a decision system?

   **Expected:** A cost-based threshold, limited contact capacity, an action for the selected customers, and a test that measures the effect of the action.

2. *Do:* Show that your model beats the baseline on a time-based test set with an interval.

   **Expected:** The report contains both values, the interval and the segment with the worst performance.

## 3. Language projects

### NLP and transformer projects

1. *Explain:* Which comparison makes a transformer project credible?

   **Expected:** The same data split for a simple baseline, the fine-tuned model and, if useful, a prompted LLM, with quality, latency and cost.

2. *Do:* Publish the table of your comparison with a recommendation.

   **Expected:** The recommendation may be the simple model if the numbers support it.

### RAG and evaluation projects

1. *Explain:* Why is the evaluation system its own project?

   **Expected:** It is reusable for all later systems and demonstrates the rarest skill among applicants: proving quality.

2. *Do:* Improve your RAG system by one measured step and document it.

   **Expected:** Before and after values on the same set, with one example that became better and one that became worse.

## 4. Agent and model projects

### Agents and multi-agent workflow

1. *Explain:* Which evidence convinces an engineer that your agent is safe enough?

   **Expected:** Permission checks in code, a list of attacks with results, limits that were triggered in tests, and complete audit logs.

2. *Do:* Show a run in which the agent was stopped by a limit or an approval.

   **Expected:** The trace shows reason, state and possible next step.

### Fine-tuning experiment

1. *Explain:* Why is a negative fine-tuning result valuable in a portfolio?

   **Expected:** It shows scientific honesty and decision skill, if the baseline, data and evaluation were sound.

2. *Do:* Write the conclusion of your experiment in five sentences.

   **Expected:** It contains the hypothesis, result, uncertainty, decision and condition for repeating it.

## 5. Production projects

### Production API and cloud application

1. *Explain:* Which three numbers belong in the README of a production project?

   **Expected:** For example p95 latency at a stated load, cost per request, and quality on the evaluation set.

2. *Do:* Perform a load test and publish the limit and the bottleneck.

   **Expected:** The report names the load at which p95 rises and the component that causes it.

## 6. The capstone

### Building the capstone

1. *Explain:* Why should the capstone have written non-goals?

   **Expected:** They protect time and quality, and they show in an interview that you can decide what not to build.

2. *Do:* Pass all acceptance tests from the project folder in the deployed environment.

   **Expected:** A table shows test, date, result and link to evidence.

### Operating and presenting

1. *Explain:* What do you learn from four weeks of operation that a demo cannot show?

   **Expected:** Real questions, changing data, costs, provider problems, user behaviour and whether your monitoring notices problems before people do.

2. *Do:* Defend your architecture for 30 minutes against an experienced engineer.

   **Expected:** You answer at least eight critical questions and write down the points that you would change.
