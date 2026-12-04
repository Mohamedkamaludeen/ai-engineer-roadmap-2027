# Learning guide

## How the roadmap is organised

Learning path → module → submodule → topic → learning point. The order of the modules is the recommended order. Each module names its prerequisites, and [CURRICULUM-MAP.md](CURRICULUM-MAP.md) shows the dependencies.

| Label | Meaning | Counts for completion |
|---|---|---|
| Core | Needed by everyone who wants to work as an AI Engineer | yes |
| Important | Needed in most roles | yes |
| Prerequisite | Needed before you can continue | yes |
| Advanced | Return to it when a project needs it | no |
| Optional | Specialisation or background | no |

## What you can skip as a software engineer

You do not need to learn REST, Git, containers, CI/CD, system design basics or testing again. Every module has the sections *You can reuse* and *You need to extend*, which show where your experience helps and where it misleads. Typical misleading habits:

- Expecting exact results. AI systems need rates, intervals and thresholds.
- Trusting a green test. One good answer proves little.
- Treating model output as your own data. It is untrusted input.
- Building for flexibility first. In this field, a small evaluation set is worth more than a large abstraction.

## Validation

| Kind | What you do | When it counts |
|---|---|---|
| Explain | Answer aloud or in writing, without looking | The same facts and reasons appear, in your own words |
| Do | Run or calculate something | The result matches the expected one |
| Apply | Decide in a small situation | Your decision is justified as well as the model answer |

For tasks with exact results, compare them directly. The exercise pages have a field that compares your output line by line. For AI outputs that vary, exact text is never required. Use the criteria, limits and rubrics of the task instead.

You assess yourself, and nothing prevents you from ticking everything. But then the map shows a lie, the exam will tell you, and no achievement unlocks.

## Classical ML and LLM applications are two crafts

| | Classical ML engineering | LLM application engineering |
|---|---|---|
| Starting point | Your data and a clear target | A general model and a task |
| Main work | Features, training, metrics, drift | Context, retrieval, tools, evaluation, safety |
| Typical inputs | Tables and measurements | Text, documents, images |
| Typical failure | Leakage, shifted data | Unsupported claims, injection, missing context |
| Modules | 03, 04, 05 | 07 to 13 |

A strong AI Engineer chooses between them and combines them. Modules 04 and 18 practise this decision.

## Several starting points

| You are | Suggestion |
|---|---|
| Backend or full-stack developer | Follow the order. Modules 13 to 15 will feel familiar |
| Frontend or mobile developer | Follow the order, and plan more time for Module 02 and for Docker, SQL and cloud basics before Module 14 |
| Data analyst | Take the exams of Modules 02 and 03 first, and plan more time for testing, APIs and Module 14 |
| Python developer | Take the exam of Module 01 first |
| Interested mainly in LLM applications | Core topics of 01 to 04, then 06 to 11, 13 and 16. Return to 05, 12 and 14 before you apply for production roles |

## Pace

| Hours per week | A realistic range for the required content with projects |
|---|---|
| 5 | 18 to 30 months |
| 10 | 9 to 15 months |
| 20 | 5 to 8 months |
| 40 | 3 to 4 months |

These are rough estimates and not promises. Your previous knowledge and the depth of your projects make a large difference.

## Remembering

- Start each session with three validation tasks from earlier topics, answered without help.
- Use *Mixed review* once a week. It asks 20 questions from all modules that you have started.
- Marking a topic for revision is not a failure. The achievement *Second Look* rewards it.
- Explain one topic a week to another person, or record it as a short video.

## Working with AI assistants while you learn

Use them as a tutor and as an examiner, not as a replacement for your own work:

- "Ask me five questions about attention, one after the other, and correct my answers."
- "Here is my explanation of data leakage. What is wrong or missing?"
- "Do not give me the solution. Give me the next hint."

Write the exercises yourself before you compare them. In projects you may use coding assistants, as in real work. Then you must be able to explain every line and every decision.

## Projects

| Type | Projects | Purpose |
|---|---|---|
| Small | 01, 02, 03, 05, 06, 07, 11, 12 | Practise one skill |
| Substantial | 04, 13, 14 | Business decisions, production and cloud |
| Flagship | 08, 09, 10, 15 | Core of your portfolio |

Each project folder contains the brief, data, expected results and a validation script. The limits in the scripts come either from measured reference results or are marked as targets of the author. Data sets are invented, and all companies and people in them are fictional.

Rate your own work with the rubric of each project. A project is complete when the checklist is finished, the rubric gives at least 70 points, and no criterion is below its minimum.

## Costs

Everything up to Module 06 runs on a normal computer. Later you need access to language models: small open models on your own computer, free quotas, or paid APIs. Set a spending limit at the provider before your first call. Projects 12 and 14 can cause GPU or cloud costs. Their briefs tell you to estimate the costs first and to remove resources afterwards.

## Sharing the journey

The roadmap is made for learning in public:

- *Export progress as JSON* creates a file without your notes and journal, which you can share.
- Good formats: "One topic, explained in three minutes", "What I got wrong this week", "Project review with evaluation results".
- Do not publish the answer keys as your own answers, and do not show personal data of real users in demos.
- People who follow along need only the archive. Each of them has their own progress in their own browser.

## When you are stuck

1. Read the prerequisite topics again and repeat their validation tasks.
2. Make the problem smaller until it works. Then add one thing at a time.
3. Write down exactly what you expected and what happened.
4. Mark the topic for revision, continue with another one, and return in three days.
