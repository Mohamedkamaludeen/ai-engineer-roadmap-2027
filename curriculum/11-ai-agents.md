# Module 11 — AI Agents and Agentic Systems

Design systems in which a model chooses the next step, and keep them bounded, observable, testable and safe. Learn equally when a plain workflow is the better engineering choice.

**Stage:** AI Application Engineer · **Milestone:** You can build an agent with tools, memory, limits and approvals, evaluate its trajectories, and defend the decision to use an agent at all.

## Learning objectives

- Distinguish workflows from agents and select the least autonomous design that solves the problem
- Implement an agent loop with planning, tool use, state, stopping rules and error recovery
- Design short-term and long-term memory with clear write, read and deletion rules
- Compare single-agent and multi-agent designs and their coordination costs
- Integrate tools through the Model Context Protocol and understand agent interoperability
- Apply permissions, human approval, sandboxing and injection defences
- Evaluate and observe agents by outcome, trajectory, cost and safety

## Prerequisites

- Module 08: tool calling, context engineering, retries and injection awareness
- Module 10: state graphs, adapters and tracing
- Module 09 for agentic RAG

## What changes for a software engineer

**You can reuse:**

- An agent loop is an event loop with a non-deterministic dispatcher; apply timeouts, idempotency and dead-letter handling
- Sagas and compensating actions apply to multi-step changes in external systems
- Least privilege and audit logs are more important here than in ordinary services

**You need to extend:**

- Errors compound: ten steps at 95% reliability succeed together only about 60% of the time
- Tests must accept several valid paths to a correct result
- Content that the agent reads can try to control it

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Agent foundations

*Autonomy is a cost you pay for flexibility. Be precise about what is autonomous.*

#### What an agent is `Core`

- [ ] AI agent fundamentals
- [ ] Agent architecture: model, tools, state, loop and environment
- [ ] Workflow vs agent
- [ ] The autonomy spectrum
- [ ] Reasoning and acting
- [ ] Agent loops
- [ ] Observation, decision, action
- [ ] Stopping conditions
- [ ] Success criteria an agent can check
- [ ] When NOT to use agents

**Validate yourself:**

1. *Explain:* What is the difference between a workflow and an agent?
2. *Apply:* Workflow or agent? Invoice processing with fixed steps; investigating why a deployment failed; translating 10,000 texts.
3. *Do:* Calculate the success rate of 12 independent steps with 97% reliability each.

#### Planning and decomposition `Core`

- [ ] Planning
- [ ] Task decomposition
- [ ] Plan-then-execute vs step-by-step
- [ ] Replanning after new information
- [ ] To-do lists as external state
- [ ] Reflection
- [ ] Verification steps with tools or tests
- [ ] Detecting loops and lack of progress
- [ ] Effort budgets

**Validate yourself:**

1. *Explain:* When does reflection help, and when does it waste tokens?
2. *Do:* Let an agent write a three-step plan before acting and compare the result with direct acting on five tasks.

### 2. Tools and actions

*An agent is as capable and as dangerous as its tools.*

#### Tool use in loops `Core`

- [ ] Tool use
- [ ] Function execution
- [ ] Choosing tools among many
- [ ] Tool results as observations
- [ ] Compacting large results
- [ ] Idempotency keys for write actions
- [ ] Dry-run mode
- [ ] Timeouts per tool
- [ ] Error recovery
- [ ] Retry, alternative tool, ask the user or stop
- [ ] Code execution as a tool
- [ ] Sandboxing
- [ ] Browser and computer use (awareness) `Advanced`

**Validate yourself:**

1. *Explain:* Why must write actions in an agent be idempotent?
2. *Do:* Make a tool fail with a useful message and with a useless one, and compare recovery over five runs.

#### MCP and interoperability `Core`

- [ ] MCP: the problem it solves
- [ ] Hosts, clients and servers
- [ ] Tools, resources and prompts in MCP
- [ ] Local (stdio) and remote (HTTP) transports
- [ ] Authorisation for remote servers
- [ ] Trust in third-party servers
- [ ] Tool description poisoning
- [ ] Limiting the number of exposed tools
- [ ] Agent interoperability
- [ ] Agent-to-agent protocols (awareness) `Important`
- [ ] Skills and instruction packages (awareness) `Important`
- [ ] Registry and governance of internal servers `Important`

**Validate yourself:**

1. *Explain:* What does the Model Context Protocol standardise?
2. *Do:* Expose `search_docs` and `get_doc` from an MCP server and call them from a client or inspector.

### 3. State and memory

*The context window is working memory. Everything that must survive belongs in storage you control.*

#### State management `Core`

- [ ] State management
- [ ] Short-term memory
- [ ] Conversation vs task state
- [ ] Scratchpads and files as memory
- [ ] Context compaction in long runs
- [ ] Checkpoints
- [ ] Resuming after failure
- [ ] Long-running agents
- [ ] Concurrency on shared state
- [ ] Versioning the state schema

**Validate yourself:**

1. *Explain:* Why is a transcript a poor representation of task state?
2. *Do:* Stop an agent in the middle of a task and resume it from stored state in a new process.

#### Long-term memory `Important`

- [ ] Long-term memory
- [ ] Semantic, episodic and procedural memory
- [ ] What to write and when
- [ ] Retrieval of memories
- [ ] Conflicts and outdated facts
- [ ] Scope per user, team or agent
- [ ] Consent, visibility and deletion
- [ ] Memory poisoning
- [ ] Evaluating whether memory helps

**Validate yourself:**

1. *Explain:* What can go wrong if an agent stores everything it hears?
2. *Do:* Design a memory record and a rule for replacing a contradictory one.

### 4. Orchestration

*Coordinate with the least machinery that works. More agents mean more places to lose information.*

#### Workflow patterns `Core`

- [ ] Agent orchestration
- [ ] Sequential agents
- [ ] Parallel agents
- [ ] Routing
- [ ] Orchestrator and workers
- [ ] Evaluator and optimiser loop
- [ ] Map-reduce over many items
- [ ] Joining and voting
- [ ] Implementing these with LangGraph or plain code
- [ ] Durable workflow engines `Important`
- [ ] Timeouts and partial results

**Validate yourself:**

1. *Explain:* When is running steps in parallel a mistake?
2. *Do:* Research five companies in parallel with a limit of three workers and combine partial results if one fails.

#### Multi-agent systems `Important`

- [ ] Multi-agent systems
- [ ] Delegation
- [ ] Context isolation as the main benefit
- [ ] Contracts for hand-offs: goal, inputs, output format, limits
- [ ] Supervisor and peer designs
- [ ] Information loss between agents
- [ ] Cost multiplication
- [ ] Conflict resolution
- [ ] When one agent with good tools is better
- [ ] Frameworks other than LangGraph (awareness) `Optional`

**Validate yourself:**

1. *Explain:* Name a good and a bad reason for several agents.
2. *Do:* Write a delegation brief for a research sub-agent.

#### Agentic RAG `Important`

- [ ] Agentic RAG
- [ ] Deciding whether to search
- [ ] Iterative search with reformulation
- [ ] Choosing between sources
- [ ] Checking sufficiency of evidence
- [ ] Stopping rules
- [ ] Cost compared with single-pass RAG
- [ ] Evaluation of search trajectories
- [ ] Deep-research style systems `Advanced`

**Validate yourself:**

1. *Explain:* When is agentic RAG worth its cost?
2. *Do:* Compare one-pass and iterative retrieval on ten simple and ten multi-hop questions.

### 5. Control and safety

*Assume that the model will sometimes choose wrongly or be manipulated. Bound the damage.*

#### Human oversight `Core`

- [ ] Human-in-the-loop
- [ ] Approval before irreversible actions
- [ ] Showing exactly what will happen
- [ ] Editing proposals
- [ ] Risk tiers for actions
- [ ] Approval fatigue
- [ ] Escalation and hand-over
- [ ] Taking over a running agent
- [ ] Responsibility and audit trail

**Validate yourself:**

1. *Explain:* Why can asking for approval at each step reduce safety?
2. *Do:* Define risk tiers for five tools of a support agent.

#### Guardrails and agent security `Core`

- [ ] Guardrails
- [ ] Tool permissions
- [ ] Least privilege and short-lived credentials
- [ ] Acting on behalf of a user
- [ ] Agent security
- [ ] Indirect prompt injection
- [ ] The dangerous combination of private data, untrusted content and outbound communication
- [ ] Egress allow-lists
- [ ] Sandboxed execution
- [ ] Spending and rate limits
- [ ] Kill switch
- [ ] Secrets never in context
- [ ] Tool supply chain

**Validate yourself:**

1. *Explain:* Which three capabilities together make data theft through injection possible?
2. *Do:* For an email assistant, propose a design in which untrusted content cannot trigger sending.

### 6. Evaluation and operations

*You cannot improve an agent you cannot replay.*

#### Agent evaluation `Core`

- [ ] Agent evaluation
- [ ] Task success defined by end state
- [ ] Simulated environments and fake tools
- [ ] Trajectory checks: forbidden, required and unnecessary steps
- [ ] Tool selection and argument accuracy
- [ ] Cost, steps and latency per success
- [ ] Repeated runs and reliability
- [ ] Failure categories
- [ ] Safety test cases
- [ ] Regression sets from incidents
- [ ] Public agent benchmarks and limits `Important`

**Validate yourself:**

1. *Explain:* Why evaluate the end state rather than the exact sequence of steps?
2. *Do:* Create a fake order system and test that the agent completes five tasks with the right final state in at least 4 of 5 runs each.

#### Agent observability `Core`

- [ ] Agent observability
- [ ] Trace per run with nested spans
- [ ] Recording decisions, inputs and results
- [ ] Replaying a run
- [ ] Progress events for users
- [ ] Metrics: success, loops, tool errors, approvals and cost
- [ ] Alerts for runaway behaviour
- [ ] Sampling for review
- [ ] Redaction
- [ ] Versioning of prompts, tools and models per run

**Validate yourself:**

1. *Explain:* What must be recorded to replay an agent run?
2. *Do:* Replay a recorded run with stored tool results and change only the prompt.

## Practical exercises

- Write an agent loop without a framework in fewer than 100 lines, with step, time and cost limits
- Solve the same task as a fixed workflow and as an agent; compare success, cost and latency over 20 runs
- Build a small MCP server that exposes two read-only tools, and connect it to a client
- Attack your own agent with a malicious document and record which control stopped it
- Build Project 10 (AI Agent with Tools) and Project 11 (Multi-Agent Research Workflow)

## Assessments

- Multiple choice (19 questions): `assessments/mcq/11-ai-agents.md`
- Interview questions (10): `assessments/interview/11-ai-agents.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/11-ai-agents.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/11-ai-agents.md`

## Related projects

- Project 10 — AI Agent with Tools: Order Assistant: `projects/10-ai-agent/README.md`
- Project 11 — Multi-Agent Research Workflow: `projects/11-multi-agent-workflow/README.md`

## Completion criteria

- [ ] All 133 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 27 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can build an agent with tools, memory, limits and approvals, evaluate its trajectories, and defend the decision to use an agent at all.
