# Interview answers — Module 11: AI Agents and Agentic Systems

## 1. When would you use an agent, and when not?

**Short answer (what must be in the first 30 seconds):** Use one when the path cannot be planned in advance and results can be checked. Do not use one for fixed processes, exact calculations or actions without a safe failure mode.

**Detailed answer:** I ask: are the steps known, is there a verifiable goal, what does a mistake cost, and what are latency and budget? If the steps are known, a workflow is cheaper and testable. Often the best design is a workflow with one agentic step, for example only for the investigation. I start without autonomy and add it where the evaluation shows a need.

**Be ready for:** How would you convince a stakeholder who wants an "agent"? What is the autonomy spectrum? How do you reduce autonomy later?

## 2. Describe an agent loop and its essential limits.

**Short answer (what must be in the first 30 seconds):** Build context, call the model, run validated tool calls, add results, repeat until the goal is met or a limit is reached.

**Detailed answer:** Limits cover steps, time, cost, identical calls and tool-specific quotas. The loop ends in a defined state: completed, needs input, needs approval, or failed with reason. Each iteration is traced and the state is saved. The goal check should use the environment, such as passing tests, rather than the model's claim.

**Be ready for:** How do you detect a lack of progress? Where do you handle errors? What do you show the user meanwhile?

## 3. How do you design memory for an agent?

**Short answer (what must be in the first 30 seconds):** Separate working context, structured task state and long-term memory, with rules for writing, reading, correcting and deleting.

**Detailed answer:** Task state is a typed object saved at checkpoints. Long-term memory stores few, useful facts with source, time and scope. Retrieval considers relevance, recency and permission. Contradictions are resolved by recency and authority. Users can see and delete what is stored. I measure whether memory improves outcomes, because irrelevant memories reduce quality.

**Be ready for:** What is memory poisoning? How do you handle deletion requests? Files or vectors?

## 4. What is MCP, and what are its risks?

**Short answer (what must be in the first 30 seconds):** An open protocol that lets AI applications discover and use tools, resources and prompts from servers. Risks are untrusted servers, excessive permissions, poisoned descriptions and leaking data between servers.

**Detailed answer:** A host runs clients that connect to servers locally or over HTTP. It reduces integration work, but every connected server adds text to the context and capabilities to the model. I allow only reviewed servers, pin versions, use per-user authorisation with narrow scopes, limit the number of tools, log calls and isolate servers with sensitive data from those that read external content.

**Be ready for:** When do you write a server rather than a function? How do you authenticate remotely? What happens with 200 tools?

## 5. Single agent or multi-agent: how do you decide?

**Short answer (what must be in the first 30 seconds):** Start with one agent. Split only for context isolation, parallel independent work, or different permissions.

**Detailed answer:** Every hand-over loses information and costs tokens. Parallel reading scales well, while parallel writing creates conflicts. If I split, I define contracts: goal, inputs, output schema, budget and failure behaviour. I compare with the single-agent baseline by success and cost on the same tasks, because multi-agent systems often use several times more tokens.

**Be ready for:** How do you resolve conflicting results? How do you trace across agents? What is a supervisor's risk?

## 6. How do you secure an agent that reads untrusted content?

**Short answer (what must be in the first 30 seconds):** Assume injection. Separate reading from acting, limit privileges and outbound channels, validate actions in code, require approval for risky ones, and test attacks continuously.

**Detailed answer:** The critical combination is private data, untrusted content and external communication. Architecture can remove one element per context, for example a reader without tools that returns structured data to a planner that never sees the raw text. Taint tracking can block actions influenced by untrusted input. Classifiers reduce noise but do not give guarantees. Monitoring and a kill switch limit the remaining risk.

**Be ready for:** Why are confirmations not sufficient? How do you handle links and images? How do you measure security?

## 7. How do you evaluate an agent before release?

**Short answer (what must be in the first 30 seconds):** Use a simulated environment with tasks, check the end state, add trajectory and safety rules, repeat runs, and report success, cost, latency and consistency.

**Detailed answer:** Tasks come from real logs and incidents and include impossible ones that should be refused or escalated. Fake tools inject errors and delays. I look at failure categories: wrong tool, wrong argument, stopped early, claimed false success. The release gate combines a minimum success rate, zero violations of critical rules and a cost limit.

**Be ready for:** How many repetitions? How do you judge text results? How do you test after release?

## 8. How do you design human-in-the-loop without making the product useless?

**Short answer (what must be in the first 30 seconds):** Classify actions by risk, automate reversible ones, batch or summarise approvals, and show the exact effect.

**Detailed answer:** The approval shows what will change, why, and which source led to it, with edit, approve and reject. The state is saved so that waiting costs nothing. Decisions are logged and used as evaluation data. If approvals are accepted 99.9% of the time, either the threshold is too low or people are not reading; sampling audits can tell which.

**Be ready for:** Who may approve? What happens after a timeout? How do you raise autonomy over time?

## 9. How do you handle failures in long-running agents?

**Short answer (what must be in the first 30 seconds):** Durable state, idempotent actions, classified errors, compensation for partial work, and a clear hand-over to people.

**Detailed answer:** I checkpoint before and after side effects and give each action a key. Transient errors are retried with limits, permanent ones change the plan, and unknown ones stop the run. For multi-system changes I define compensating actions as in a saga. Deployments must be able to resume older state versions or finish them on the old version.

**Be ready for:** How do you test a crash? How do you migrate running tasks? What is exactly-once in practice?

## 10. Explain common orchestration patterns with an example for each.

**Short answer (what must be in the first 30 seconds):** Chain, routing, parallelisation, orchestrator with workers, and evaluator-optimiser.

**Detailed answer:** Chain: draft, then translate, then check terminology. Routing: billing or technical question. Parallelisation: check a contract against ten rules at the same time. Orchestrator and workers: split research into topics decided at run time. Evaluator-optimiser: improve code until the tests pass or the budget ends. Most are ordinary control flow and need no agent framework.

**Be ready for:** Which one is easiest to test? Where do you validate? How do you limit an optimiser loop?
