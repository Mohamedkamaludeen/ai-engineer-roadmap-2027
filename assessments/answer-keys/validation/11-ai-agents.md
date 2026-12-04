# Validation answers — Module 11: AI Agents and Agentic Systems

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Agent foundations

### What an agent is

1. *Explain:* What is the difference between a workflow and an agent?

   **Expected:** In a workflow, code decides the order of steps and the model fills in some of them. In an agent, the model decides which step comes next based on observations.

2. *Apply:* Workflow or agent? Invoice processing with fixed steps; investigating why a deployment failed; translating 10,000 texts.

   **Expected:** Workflow; agent (the path depends on findings); batch job with single calls.

3. *Do:* Calculate the success rate of 12 independent steps with 97% reliability each.

   **Expected:** 0.97¹² ≈ 69%. Verification or fewer steps are needed.

### Planning and decomposition

1. *Explain:* When does reflection help, and when does it waste tokens?

   **Expected:** It helps when the critique has new evidence, such as test results, a schema error or a checklist. Asking a model to reconsider without new information often changes little or makes a right answer wrong.

2. *Do:* Let an agent write a three-step plan before acting and compare the result with direct acting on five tasks.

   **Expected:** A table compares success, steps and cost. Planning helps mainly on longer tasks.

## 2. Tools and actions

### Tool use in loops

1. *Explain:* Why must write actions in an agent be idempotent?

   **Expected:** A step can be repeated after a timeout, crash or confused decision. An idempotency key makes the second call harmless.

2. *Do:* Make a tool fail with a useful message and with a useless one, and compare recovery over five runs.

   **Expected:** With "date must be YYYY-MM-DD" the agent corrects itself. With "Error 500" it repeats the same call or gives up.

### MCP and interoperability

1. *Explain:* What does the Model Context Protocol standardise?

   **Expected:** How an AI application discovers and calls external tools, resources and prompts. One server can serve many clients, instead of writing one integration for each pair.

2. *Do:* Expose `search_docs` and `get_doc` from an MCP server and call them from a client or inspector.

   **Expected:** The client lists two tools with schemas and receives results. An unknown document gives a clear error.

## 3. State and memory

### State management

1. *Explain:* Why is a transcript a poor representation of task state?

   **Expected:** It is long, mixes facts with attempts, and loses details when compressed. A structured state with goals, decisions, open items and results is smaller, testable and safe to resume from.

2. *Do:* Stop an agent in the middle of a task and resume it from stored state in a new process.

   **Expected:** Completed steps are not repeated, and the final result equals an uninterrupted run.

### Long-term memory

1. *Explain:* What can go wrong if an agent stores everything it hears?

   **Expected:** Outdated, wrong, sensitive or injected statements influence later sessions, retrieval becomes noisy, and deletion duties are hard to fulfil. Write selectively, with source, date and scope.

2. *Do:* Design a memory record and a rule for replacing a contradictory one.

   **Expected:** The record has subject, fact, source, time, scope and expiry. A newer statement from the user replaces the old one, and history is kept for audit.

## 4. Orchestration

### Workflow patterns

1. *Explain:* When is running steps in parallel a mistake?

   **Expected:** When they depend on each other's decisions or write to the same resource. Parallel edits of a shared document create conflicts and inconsistent assumptions.

2. *Do:* Research five companies in parallel with a limit of three workers and combine partial results if one fails.

   **Expected:** The report lists four results and one clearly marked failure within the deadline.

### Multi-agent systems

1. *Explain:* Name a good and a bad reason for several agents.

   **Expected:** Good: separate contexts for large independent searches, different permissions, or parallel work. Bad: copying a company's job titles without a technical need.

2. *Do:* Write a delegation brief for a research sub-agent.

   **Expected:** It contains the question, scope, sources allowed, output schema, budget and what to do if nothing is found.

### Agentic RAG

1. *Explain:* When is agentic RAG worth its cost?

   **Expected:** For multi-part or comparative questions where the next search depends on earlier findings. For simple lookups, single-pass hybrid retrieval is faster, cheaper and usually as good.

2. *Do:* Compare one-pass and iterative retrieval on ten simple and ten multi-hop questions.

   **Expected:** The gain is concentrated in multi-hop questions, and cost per question rises for all. Add a router.

## 5. Control and safety

### Human oversight

1. *Explain:* Why can asking for approval at each step reduce safety?

   **Expected:** People stop reading and click yes. Reserve approvals for actions with real consequences and show a precise, short summary of the effect.

2. *Do:* Define risk tiers for five tools of a support agent.

   **Expected:** Read order: automatic. Draft reply: automatic. Send reply: automatic within a policy or approval. Refund under 50: limit and audit. Refund over 50: approval.

### Guardrails and agent security

1. *Explain:* Which three capabilities together make data theft through injection possible?

   **Expected:** Access to private data, exposure to untrusted content, and a way to send data out. Remove at least one of them.

2. *Do:* For an email assistant, propose a design in which untrusted content cannot trigger sending.

   **Expected:** One component reads mail without send permission and returns structured data. Sending needs a user-approved draft and an allowed recipient.

## 6. Evaluation and operations

### Agent evaluation

1. *Explain:* Why evaluate the end state rather than the exact sequence of steps?

   **Expected:** Several paths can be correct. Checking the resulting database, file or message is robust. Trajectory checks then add limits such as "never call delete" or "at most 10 steps".

2. *Do:* Create a fake order system and test that the agent completes five tasks with the right final state in at least 4 of 5 runs each.

   **Expected:** The report shows the success rate per task and the steps and cost of successful runs.

### Agent observability

1. *Explain:* What must be recorded to replay an agent run?

   **Expected:** Versions of prompt, tools and model, the parameters, all model inputs and outputs, tool results with timestamps, and external decisions such as approvals.

2. *Do:* Replay a recorded run with stored tool results and change only the prompt.

   **Expected:** You see at which step the new prompt decides differently, without touching real systems.
