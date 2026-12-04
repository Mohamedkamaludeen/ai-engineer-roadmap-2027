# Module 20 — Portfolio and Capstone

Turn fifteen progressively harder projects into public proof of ability: clean repositories, honest evaluations, architecture documents and a final production-style system you can defend line by line.

**Stage:** Production AI Engineer · **Milestone:** Your portfolio contains at least three substantial projects and a deployed capstone, each with evaluation results and decisions you can explain.

## Learning objectives

- Plan projects that show different skills instead of repeating one application
- Apply engineering standards to each project: structure, tests, documentation and reproducibility
- Publish evaluation results including failures and limits
- Design, build, deploy and operate the capstone with security, monitoring and cost control
- Present each project to a user, an engineer and an interviewer

## Prerequisites

- Each project lists its own prerequisites; work on them alongside the modules, not at the end
- For the capstone: Modules 08, 09, 11, 13, 14, 15, 16 and 18

## What changes for a software engineer

**You can reuse:**

- Product thinking, code review, CI/CD, documentation and operations are your advantage over many applicants
- Reuse your own components between projects, as you would in a professional team

**You need to extend:**

- A demo shows that something can work; an evaluation shows how often it works
- Document data sources, licences and risks in the same way as the API

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Portfolio strategy

*Three excellent projects with evidence beat fifteen demos.*

#### Selecting and scoping projects `Core`

- [ ] Claim-driven project choice
- [ ] Covering different skills
- [ ] Real users or realistic problems
- [ ] Minimum valuable version
- [ ] Scope limits
- [ ] Data with clear rights
- [ ] Time boxes instead of deadlines
- [ ] Flagship vs small projects
- [ ] When to stop
- [ ] Avoiding tutorial copies

**Validate yourself:**

1. *Explain:* What is a portfolio claim?
2. *Do:* Write claims for three flagship projects and check that they prove different abilities.

#### Professional repositories `Core`

- [ ] Repository structure
- [ ] README with problem, result and quick start
- [ ] Reproducible environment
- [ ] Tests and CI
- [ ] Sample data and licences
- [ ] Configuration without secrets
- [ ] Architecture diagram
- [ ] Decision records
- [ ] Evaluation folder
- [ ] Change log
- [ ] Issues as visible planning
- [ ] Demo video or screenshots
- [ ] Accessibility of the demo

**Validate yourself:**

1. *Explain:* What should a reader understand in the first 30 seconds of your README?
2. *Do:* Let another person clone your repository and run it without help.

### 2. Foundation projects

*These establish engineering quality on problems with exact answers.*

#### Python and data projects `Core`

- [ ] Python automation application (Project 01)
- [ ] Data analysis application (Project 02)
- [ ] Exact expected outputs
- [ ] Data validation
- [ ] Unit tests
- [ ] Command-line design
- [ ] Reproducible analysis
- [ ] Communicating findings

**Validate yourself:**

1. *Explain:* Why start the portfolio with a deterministic project?
2. *Do:* Compare the output of Project 01 with the provided expected files.

#### Classical ML and deep learning projects `Core`

- [ ] Classical ML prediction service (Project 03)
- [ ] Customer churn with business decision (Project 04)
- [ ] Deep learning application (Project 05)
- [ ] Baselines
- [ ] Leakage checks
- [ ] Model card
- [ ] API with validation
- [ ] Error analysis
- [ ] Experiment log

**Validate yourself:**

1. *Explain:* What turns a churn model into a decision system?
2. *Do:* Show that your model beats the baseline on a time-based test set with an interval.

### 3. Language projects

*From classical text models to grounded generation.*

#### NLP and transformer projects `Core`

- [ ] NLP application (Project 06)
- [ ] Transformer-based application (Project 07)
- [ ] Baseline comparison
- [ ] Latency measurement
- [ ] LLM-powered application as a component
- [ ] Structured output
- [ ] Content safety
- [ ] Cost record

**Validate yourself:**

1. *Explain:* Which comparison makes a transformer project credible?
2. *Do:* Publish the table of your comparison with a recommendation.

#### RAG and evaluation projects `Core`

- [ ] Document-based RAG application (Project 08)
- [ ] Evaluation framework (Project 09)
- [ ] Labelled questions
- [ ] Retrieval and answer metrics
- [ ] Verified citations
- [ ] Abstention
- [ ] Failure taxonomy
- [ ] Regression gate

**Validate yourself:**

1. *Explain:* Why is the evaluation system its own project?
2. *Do:* Improve your RAG system by one measured step and document it.

### 4. Agent and model projects

*Show control, not only capability.*

#### Agents and multi-agent workflow `Core`

- [ ] AI agent application (Project 10)
- [ ] Multi-agent workflow (Project 11)
- [ ] Typed tools
- [ ] Limits and approvals
- [ ] Attack tests
- [ ] Trajectory evaluation
- [ ] Comparison with a simpler design
- [ ] Replay of runs

**Validate yourself:**

1. *Explain:* Which evidence convinces an engineer that your agent is safe enough?
2. *Do:* Show a run in which the agent was stopped by a limit or an approval.

#### Fine-tuning experiment `Important`

- [ ] Fine-tuning experiment (Project 12)
- [ ] Hypothesis and criteria
- [ ] Dataset card
- [ ] Baselines
- [ ] Results with intervals
- [ ] Regression and safety checks
- [ ] Cost
- [ ] Decision including a negative result

**Validate yourself:**

1. *Explain:* Why is a negative fine-tuning result valuable in a portfolio?
2. *Do:* Write the conclusion of your experiment in five sentences.

### 5. Production projects

*This is where senior software experience becomes visible.*

#### Production API and cloud application `Core`

- [ ] Production AI API (Project 13)
- [ ] Cloud-deployed AI application (Project 14)
- [ ] Authentication and rate limits
- [ ] Streaming and queues
- [ ] Observability
- [ ] Load test
- [ ] Infrastructure as code
- [ ] Identity without keys
- [ ] Budget alerts
- [ ] Recovery test

**Validate yourself:**

1. *Explain:* Which three numbers belong in the README of a production project?
2. *Do:* Perform a load test and publish the limit and the bottleneck.

### 6. The capstone

*One system that brings everything together and that you operate for at least four weeks.*

#### Building the capstone `Core`

- [ ] Final end-to-end AI Engineer capstone (Project 15)
- [ ] Requirements and non-goals
- [ ] Architecture document
- [ ] Data processing
- [ ] Embeddings, RAG and vector database
- [ ] Agent or tool use within limits
- [ ] API and database integration
- [ ] Authentication and authorisation
- [ ] Security tests
- [ ] Docker and CI/CD
- [ ] Cloud deployment
- [ ] Monitoring and logging
- [ ] Cost and latency awareness
- [ ] Acceptance tests
- [ ] Milestones

**Validate yourself:**

1. *Explain:* Why should the capstone have written non-goals?
2. *Do:* Pass all acceptance tests from the project folder in the deployed environment.

#### Operating and presenting `Core`

- [ ] Running the system for real users
- [ ] Weekly quality review
- [ ] Incident log
- [ ] Changing a model or index safely
- [ ] Final evaluation report
- [ ] Architecture defence
- [ ] Demo script with backup
- [ ] Public article or video
- [ ] Reflection on the whole journey
- [ ] Maintenance or shutdown plan

**Validate yourself:**

1. *Explain:* What do you learn from four weeks of operation that a demo cannot show?
2. *Do:* Defend your architecture for 30 minutes against an experienced engineer.

## Practical exercises

- Choose your three flagship projects and write the one-sentence claim that each should prove
- Create a repository template with tests, CI, evaluation folder and README structure
- Publish one evaluation report that contains at least three failures
- Hold a 20-minute demo of the capstone for one engineer and one non-engineer
- Build Project 15 (Complete AI Engineer Capstone)

## Assessments

- Multiple choice (18 questions): `assessments/mcq/20-portfolio-capstone.md`
- Interview questions (10): `assessments/interview/20-portfolio-capstone.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/20-portfolio-capstone.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/20-portfolio-capstone.md`

## Related projects

- Project 15 — Complete AI Engineer Capstone: Service Desk Copilot: `projects/15-final-capstone/README.md`

## Completion criteria

- [ ] All 107 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 22 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"
- [ ] At least three projects are completed, and at least one of them is a flagship project

**Milestone achievement:** Your portfolio contains at least three substantial projects and a deployed capstone, each with evaluation results and decisions you can explain.
