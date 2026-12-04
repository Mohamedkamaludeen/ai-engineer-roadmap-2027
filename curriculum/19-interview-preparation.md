# Module 19 — AI Engineer Interview and Career Preparation

Turn knowledge into clear answers under pressure: coding, SQL, ML theory, LLM and agent questions, system design, incidents, behavioural stories, and a portfolio that proves your claims.

**Stage:** Production AI Engineer · **Milestone:** You can pass a realistic mock interview loop and present two of your projects with evidence, trade-offs and honest limits.

## Learning objectives

- Solve practical Python, data-structure and SQL tasks aloud within a time limit
- Explain ML, statistics, deep learning, transformer and LLM fundamentals in one minute and in five
- Answer RAG, agent, fine-tuning, MLOps, cloud and security questions with examples from your projects
- Run an AI system design interview from clarification to risks
- Analyse production incidents calmly and in order
- Present projects, a resume and a profile truthfully and convincingly

## Prerequisites

- Modules 01 to 18, or the subset that matches the target role
- At least three finished projects

## What changes for a software engineer

**You can reuse:**

- Your senior experience is a strength: architecture, incidents, mentoring and delivery
- Frame the change as an extension of your engineering career and not as a restart

**You need to extend:**

- You must show statistical judgement and model intuition, not only software skills
- Expect questions about evaluation and failures of your own AI projects

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Understanding the process

*Different companies use the title "AI Engineer" for different jobs. Prepare for the actual one.*

#### Roles and interview formats `Core`

- [ ] AI Engineer, ML Engineer, Data Scientist, MLOps and Applied Scientist compared
- [ ] Reading a job description
- [ ] Typical stages
- [ ] Take-home tasks
- [ ] Use of AI assistants in interviews and company rules
- [ ] Questions that you ask the company
- [ ] Preparation plan by gap analysis
- [ ] Compensation research (awareness) `Optional`
- [ ] Handling rejection and feedback

**Validate yourself:**

1. *Explain:* How do an AI Engineer and an ML Engineer role typically differ?
2. *Do:* Take three job descriptions and mark each requirement as strong, medium or gap.

### 2. Coding interviews

*Practical fluency matters more than rare algorithms, but the basics must be automatic.*

#### Python coding interviews `Core`

- [ ] Python coding interviews
- [ ] Clarifying input and edge cases
- [ ] Thinking aloud
- [ ] Dictionaries, sets and Counter
- [ ] Sorting with keys
- [ ] String processing
- [ ] Generators
- [ ] Writing tests quickly
- [ ] Complexity analysis
- [ ] Refactoring under questions
- [ ] Debugging unknown code
- [ ] NumPy without loops
- [ ] Implementing a metric or layer from scratch

**Validate yourself:**

1. *Explain:* What do interviewers usually evaluate besides a correct result?
2. *Do:* In 25 minutes: group log lines by user, find sessions with gaps over 30 minutes, and test it.

#### Data structures and algorithms for AI engineering `Core`

- [ ] Data structures and algorithms relevant to AI engineering
- [ ] Hash maps
- [ ] Heaps for top-k
- [ ] Two pointers and sliding window
- [ ] Binary search
- [ ] Graph traversal for workflows
- [ ] Topological sorting for pipelines
- [ ] Dynamic programming basics: edit distance
- [ ] Tries and prefix matching `Important`
- [ ] LRU cache
- [ ] Rate limiter
- [ ] Interval merging
- [ ] Streaming algorithms `Important`
- [ ] Big-O for vector search

**Validate yourself:**

1. *Explain:* Which structure do you use to keep the top 100 of a billion scores, and what does it cost?
2. *Do:* Implement an LRU cache with O(1) operations.

#### SQL interviews `Core`

- [ ] SQL interviews
- [ ] Joins and their row counts
- [ ] Window functions
- [ ] Retention and funnel queries
- [ ] Sessionisation
- [ ] Deduplication
- [ ] NULL handling
- [ ] Percentiles
- [ ] Date handling
- [ ] Reading plans and indexes
- [ ] Feature queries without leakage

**Validate yourself:**

1. *Explain:* What is the difference between WHERE and HAVING, and where does a window-function filter go?
2. *Do:* Write a query for the share of users who return within 7 days after their first use.

### 3. Theory interviews

*Give the short answer first, then depth on request.*

#### ML and statistics interviews `Core`

- [ ] ML fundamentals interviews
- [ ] Bias and variance
- [ ] Regularisation
- [ ] Trees vs linear models
- [ ] Metric selection
- [ ] Imbalance
- [ ] Leakage
- [ ] Cross-validation
- [ ] Statistics interviews
- [ ] p-values and intervals
- [ ] A/B test design
- [ ] Bayes questions
- [ ] Expected value puzzles
- [ ] Explaining to non-experts

**Validate yourself:**

1. *Explain:* Explain precision and recall to a customer service manager in three sentences.
2. *Do:* Estimate the sample size issue: can 200 users per group detect a change from 10% to 11%?

#### Deep learning and transformer interviews `Core`

- [ ] Deep learning interviews
- [ ] Backpropagation explanation
- [ ] Vanishing gradients
- [ ] Normalisation and dropout
- [ ] Optimisers
- [ ] Debugging training
- [ ] Transformer interviews
- [ ] Attention with shapes
- [ ] Positional information
- [ ] Encoder vs decoder
- [ ] KV cache
- [ ] Complexity
- [ ] Tokenisation effects
- [ ] Parameter counting

**Validate yourself:**

1. *Explain:* Explain attention at a whiteboard in two minutes.
2. *Do:* Write scaled dot-product attention in NumPy from memory.

### 4. LLM system interviews

*Use your projects as evidence in each answer.*

#### LLM, RAG and agent interviews `Core`

- [ ] LLM interviews
- [ ] Training stages
- [ ] Sampling
- [ ] Hallucination
- [ ] Model choice and cost
- [ ] Structured output
- [ ] RAG interviews
- [ ] Chunking, hybrid search and reranking
- [ ] Retrieval metrics
- [ ] Debugging wrong answers
- [ ] Agent interviews
- [ ] Workflow vs agent
- [ ] Tool safety
- [ ] Memory
- [ ] Agent evaluation
- [ ] Prompt injection

**Validate yourself:**

1. *Explain:* Answer in 90 seconds: "How would you reduce hallucinations in your assistant?"
2. *Do:* Debug aloud: "RAG answers are outdated although the documents are new."

#### Fine-tuning, MLOps, cloud and security interviews `Core`

- [ ] Fine-tuning interviews
- [ ] RAG vs fine-tuning
- [ ] LoRA mathematics
- [ ] Dataset quality
- [ ] MLOps interviews
- [ ] Registry, drift and release
- [ ] GPU serving
- [ ] Cloud AI interviews
- [ ] Identity, networking and cost
- [ ] Security interviews
- [ ] OWASP risks
- [ ] Privacy and governance
- [ ] Evaluation as a common theme

**Validate yourself:**

1. *Explain:* "Why did you not fine-tune?" Give a strong answer.
2. *Do:* Prepare one concrete example from your projects for each of these areas.

### 5. Design and incident interviews

*Structure keeps you calm.*

#### AI system design interviews `Core`

- [ ] AI system design interviews
- [ ] Time plan
- [ ] Clarifying questions
- [ ] Estimates
- [ ] Baseline design
- [ ] Deep dive selection
- [ ] Failure and fallback
- [ ] Evaluation and monitoring
- [ ] Security
- [ ] Cost
- [ ] Evolution
- [ ] Reading the interviewer's signals
- [ ] Correcting your own mistakes

**Validate yourself:**

1. *Explain:* What do you do if you notice a mistake in your design after 20 minutes?
2. *Do:* Run a 45-minute mock interview on a scenario from Module 18 and receive written feedback.

#### Production incident scenarios `Core`

- [ ] Production incident scenarios
- [ ] Limiting damage first
- [ ] Forming hypotheses
- [ ] Using traces and versions
- [ ] Communicating
- [ ] Rollback decisions
- [ ] Root cause vs contributing factors
- [ ] Prevention with tests and alerts
- [ ] Typical AI incidents: cost spike, provider slowdown, quality drop, data leak, index error

**Validate yourself:**

1. *Explain:* In which order do you work in an incident?
2. *Do:* Solve aloud: "Costs have risen tenfold since midnight, users unchanged."

### 6. Presenting yourself

*Evidence beats adjectives.*

#### Project explanation and architecture discussion `Core`

- [ ] Project explanation
- [ ] Two-minute version and deep version
- [ ] Problem, constraints, decisions, result, lesson
- [ ] Architecture discussion
- [ ] Trade-off analysis
- [ ] Numbers: quality, latency, cost
- [ ] What failed and what you changed
- [ ] Your own contribution
- [ ] Demo with a backup plan
- [ ] Portfolio presentation

**Validate yourself:**

1. *Explain:* Which question should each project story answer?
2. *Do:* Record a two-minute explanation of your strongest project.

#### Behavioral questions `Core`

- [ ] Behavioral questions
- [ ] Situation, task, action, result and reflection
- [ ] Conflict, failure, leadership and ambiguity
- [ ] Influencing without authority
- [ ] Ethics and saying no
- [ ] Motivation for the change to AI
- [ ] Senior signals
- [ ] Avoiding blame
- [ ] Asking good questions

**Validate yourself:**

1. *Explain:* How do you answer "Tell me about a failure"?
2. *Do:* Write six stories that cover failure, conflict, leadership, ambiguity, technical depth and customer focus.

#### Resume and LinkedIn preparation `Core`

- [ ] Resume and LinkedIn preparation
- [ ] Target role and headline
- [ ] Achievement statements with evidence
- [ ] Translating senior software experience
- [ ] AI projects section with links and metrics
- [ ] Skills that you can defend
- [ ] Removing buzzwords
- [ ] Honest wording about level
- [ ] Public writing and talks
- [ ] Profile consistency
- [ ] Ethical use of AI for applications

**Validate yourself:**

1. *Explain:* What makes an achievement statement strong?
2. *Do:* Rewrite five statements in your resume and check that you can explain each for ten minutes.

## Practical exercises

- Record a two-minute explanation for each of the 20 most common concepts and listen to it
- Complete three mock interviews: coding, system design, project discussion
- Write six behavioural stories with numbers
- Ask a reviewer to find one unsupported claim in your resume
- Use the interview mode in the dashboard until at least 80% of the questions are rated "confident"

## Assessments

- Multiple choice (18 questions): `assessments/mcq/19-interview-preparation.md`
- Interview questions (10): `assessments/interview/19-interview-preparation.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/19-interview-preparation.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/19-interview-preparation.md`

## Completion criteria

- [ ] All 155 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 26 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can pass a realistic mock interview loop and present two of your projects with evidence, trade-offs and honest limits.
