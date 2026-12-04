# Validation answers — Module 19: AI Engineer Interview and Career Preparation

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Understanding the process

### Roles and interview formats

1. *Explain:* How do an AI Engineer and an ML Engineer role typically differ?

   **Expected:** AI Engineers mainly build products with existing models: prompts, retrieval, agents, evaluation and integration. ML Engineers focus more on training, features and model operations. Titles vary, so read the tasks.

2. *Do:* Take three job descriptions and mark each requirement as strong, medium or gap.

   **Expected:** You have a list of no more than five gaps with a task for each.

## 2. Coding interviews

### Python coding interviews

1. *Explain:* What do interviewers usually evaluate besides a correct result?

   **Expected:** Clarifying questions, structure, edge cases, testing, communication, and reaction to hints.

2. *Do:* In 25 minutes: group log lines by user, find sessions with gaps over 30 minutes, and test it.

   **Expected:** Working code with tests for one event, equal times and unsorted input, and a stated complexity.

### Data structures and algorithms for AI engineering

1. *Explain:* Which structure do you use to keep the top 100 of a billion scores, and what does it cost?

   **Expected:** A min-heap of size 100: O(n log 100) time and constant memory.

2. *Do:* Implement an LRU cache with O(1) operations.

   **Expected:** Use an ordered dictionary or a dictionary plus a linked list. Tests cover eviction, update and access order.

### SQL interviews

1. *Explain:* What is the difference between WHERE and HAVING, and where does a window-function filter go?

   **Expected:** WHERE filters rows before grouping, HAVING filters groups. Window results are filtered in an outer query or with QUALIFY, if the database supports it.

2. *Do:* Write a query for the share of users who return within 7 days after their first use.

   **Expected:** It calculates the first date per user, joins later events in the window, counts distinct users and divides by the cohort size.

## 3. Theory interviews

### ML and statistics interviews

1. *Explain:* Explain precision and recall to a customer service manager in three sentences.

   **Expected:** "When the system raises an alert, precision tells how often it is right. Recall tells how many of the real problems it finds. We can trade one for the other, so we must decide which error costs you more."

2. *Do:* Estimate the sample size issue: can 200 users per group detect a change from 10% to 11%?

   **Expected:** No. The standard error of the difference is about 3 points, so an effect of 1 point needs roughly 15,000 users per group.

### Deep learning and transformer interviews

1. *Explain:* Explain attention at a whiteboard in two minutes.

   **Expected:** Tokens create queries, keys and values; scores are scaled dot products; softmax gives weights; the output is a weighted sum of values; several heads work in parallel; a mask hides the future.

2. *Do:* Write scaled dot-product attention in NumPy from memory.

   **Expected:** Six to ten lines with correct shapes, a stable softmax and an optional mask.

## 4. LLM system interviews

### LLM, RAG and agent interviews

1. *Explain:* Answer in 90 seconds: "How would you reduce hallucinations in your assistant?"

   **Expected:** Measure first, then improve retrieval and grounding, allow abstention, verify citations in code, take exact values from tools, and monitor samples. Name a result from your project.

2. *Do:* Debug aloud: "RAG answers are outdated although the documents are new."

   **Expected:** You check ingestion logs, versions in the index, caches, ranking by date and the prompt context in a clear order.

### Fine-tuning, MLOps, cloud and security interviews

1. *Explain:* "Why did you not fine-tune?" Give a strong answer.

   **Expected:** "The failures came from missing facts, which retrieval solved. A prompt reached 94% format validity. Fine-tuning would add ownership cost without solving the main error. I would reconsider at ten times the volume."

2. *Do:* Prepare one concrete example from your projects for each of these areas.

   **Expected:** A table with situation, decision, number and lesson for every area.

## 5. Design and incident interviews

### AI system design interviews

1. *Explain:* What do you do if you notice a mistake in your design after 20 minutes?

   **Expected:** Say it openly, explain the effect, correct the part and continue. This shows judgement.

2. *Do:* Run a 45-minute mock interview on a scenario from Module 18 and receive written feedback.

   **Expected:** The feedback covers the seven dimensions of the rubric, and you name two improvements.

### Production incident scenarios

1. *Explain:* In which order do you work in an incident?

   **Expected:** Assess impact, limit the damage, communicate, find the cause with evidence, fix, verify, review and prevent.

2. *Do:* Solve aloud: "Costs have risen tenfold since midnight, users unchanged."

   **Expected:** You check usage by feature, tenant and model, look for loops and retries, set an emergency limit, find the release at midnight, and add an alert and a limit.

## 6. Presenting yourself

### Project explanation and architecture discussion

1. *Explain:* Which question should each project story answer?

   **Expected:** What problem was solved for whom, which decision was difficult and why, how you know that it works, and what you would do differently.

2. *Do:* Record a two-minute explanation of your strongest project.

   **Expected:** It contains one trade-off and at least two measured numbers and needs no slides.

### Behavioral questions

1. *Explain:* How do you answer "Tell me about a failure"?

   **Expected:** Choose a real one with your responsibility, describe impact and your reaction, and show what has changed permanently since then.

2. *Do:* Write six stories that cover failure, conflict, leadership, ambiguity, technical depth and customer focus.

   **Expected:** Each takes two minutes, contains a number and an honest reflection.

### Resume and LinkedIn preparation

1. *Explain:* What makes an achievement statement strong?

   **Expected:** Action, object, measured effect and context, for example "Reduced wrong answers of a policy assistant from 21% to 8% on 240 test questions by hybrid search and reranking".

2. *Do:* Rewrite five statements in your resume and check that you can explain each for ten minutes.

   **Expected:** Every statement has evidence, and everything that cannot be defended is gone.
