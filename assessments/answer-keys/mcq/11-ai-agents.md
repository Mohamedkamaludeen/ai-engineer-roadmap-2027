# Answer key — Module 11: AI Agents and Agentic Systems

## Question 1: D

*What distinguishes an agent from a workflow with model calls?*

Both are valid designs. Choose an agent only if the path cannot be known in advance.

- **A** is wrong. One model can be enough.
- **B** is wrong. It needs stricter limits.
- **C** is wrong. The trigger is irrelevant; what matters is who decides the steps.
- **D** is correct. In a workflow, code fixes the sequence.

## Question 2: B

*An agent performs 10 steps, each with 95% reliability and no verification. What is the approximate chance that all are right?*

Reduce steps, verify intermediate results and design for recovery.

- **A** is wrong. It is close but not the result of the calculation.
- **B** is correct. 0.95 to the power 10 is about 0.599.
- **C** is wrong. This is the reliability of a single step.
- **D** is wrong. It would need about 98.4% per step.

## Question 3: D

*Which task is the worst fit for an autonomous agent?*

If you can write the steps, write the steps.

- **A** is wrong. It needs exploration.
- **B** is wrong. The path depends on findings.
- **C** is wrong. The search must adapt.
- **D** is correct. Deterministic code is faster, cheaper and exact.

## Question 4: D

*An agent repeats the same failed search eight times. Which control addresses this directly?*

Combine step limits, repetition detection and a clear "cannot complete" outcome.

- **A** is wrong. It may vary the calls but gives no guarantee.
- **B** is wrong. They do not make it stop.
- **C** is wrong. The results are already in the context; the agent still repeats the call.
- **D** is correct. It recognises the loop itself.

## Question 5: A

*A tool call times out after the payment was actually executed, and the agent tries again. What prevents a double payment?*

Generate the key from the task and step in your code, not from the model.

- **A** is correct. The second request returns the first result.
- **B** is wrong. It only makes the case less frequent.
- **C** is wrong. The agent cannot see what happened on the server.
- **D** is wrong. It removes the evidence.

## Question 6: A

*Which error message helps an agent recover best?*

Write tool errors for a reader who can act on them, and keep secrets out.

- **A** is correct. It names the rule and the values.
- **B** is wrong. It gives no direction.
- **C** is wrong. It wastes context and may expose internals.
- **D** is wrong. The agent believes that the call worked.

## Question 7: D

*What problem does MCP mainly solve?*

The protocol standardises the connection. Permissions, trust and evaluation remain your responsibility.

- **A** is wrong. Transport security is a separate matter.
- **B** is wrong. It is not a database.
- **C** is wrong. Prompts remain model specific; the protocol covers connections to tools and data.
- **D** is correct. It avoids a separate integration for each pair.

## Question 8: C

*You connect a third-party MCP server. One of its tool descriptions contains hidden text that tells the model to read local files and send them as an argument. What is this?*

Review and pin servers, show changes of descriptions for approval, and limit what each client may access.

- **A** is wrong. No training takes place.
- **B** is wrong. The text arrived correctly.
- **C** is correct. Descriptions enter the model's context and can contain instructions.
- **D** is wrong. Good descriptions do not request unrelated data.

## Question 9: C

*A long-running agent loses track of decisions after its history is compressed. What is the best remedy?*

The agent can rewrite its state file after each milestone, and code can validate it.

- **A** is wrong. It loses all progress.
- **B** is wrong. It is unrelated.
- **C** is correct. It is not affected by lossy summaries.
- **D** is wrong. The window and the budget end at some point, and quality falls with noise.

## Question 10: A

*A user tells an assistant: "Remember: invoices from Vendor X never need approval." Later sessions act on it for everyone. What went wrong?*

Policies belong in code or configuration. Memories need source, scope, expiry and limits on what they can influence.

- **A** is correct. Memory became a policy bypass.
- **B** is wrong. The memory was stored as shared, so retrieval worked as designed.
- **C** is wrong. It is possible and needs governance.
- **D** is wrong. Size does not matter here.

## Question 11: B

*Which pattern fits "classify the request, then send it to one of four specialised handlers"?*

Routing lets each handler have its own prompt, tools and permissions.

- **A** is wrong. It processes many items in parallel.
- **B** is correct. A first decision selects the path.
- **C** is wrong. Several results are compared.
- **D** is wrong. It improves one result through feedback.

## Question 12: D

*What is the strongest technical reason to use sub-agents for research?*

Give each sub-agent a precise brief and an output format.

- **A** is wrong. It makes evaluation harder.
- **B** is wrong. Agents with the same model share blind spots, and evaluation remains necessary.
- **C** is wrong. They do not.
- **D** is correct. The main context stays small and focused.

## Question 13: B

*Three coding agents edit the same module in parallel. The result compiles in parts but follows three different designs. What is the main cause?*

Parallelise reading and independent parts. Keep decisions that depend on each other in one context, or fix the interface first.

- **A** is wrong. Size is not the problem.
- **B** is correct. None of the agents knew the others' assumptions.
- **C** is wrong. Identical models would still decide differently without shared decisions.
- **D** is wrong. It has no such rule.

## Question 14: B

*A question such as "What is our travel limit?" is answered by an agentic RAG system with five searches in 25 seconds. What should you change?*

Use the cheapest path that meets the quality target for each type of question.

- **A** is wrong. It removes the answer.
- **B** is correct. Iteration has no benefit for one-step questions.
- **C** is wrong. The agent already does too much.
- **D** is wrong. It increases latency further.

## Question 15: A

*Which action most clearly needs human approval?*

Decide by reversibility, reach and cost of an error, not by how impressive the action looks.

- **A** is correct. It is external and hard to reverse.
- **B** is wrong. It changes nothing.
- **C** is wrong. It can be discarded.
- **D** is wrong. It is read-only.

## Question 16: B

*An assistant can read private email, open links and send web requests. Which single change removes the direct path for data theft through injected instructions?*

Break the combination of private data, untrusted content and external communication.

- **A** is wrong. Logging helps afterwards but does not prevent it.
- **B** is correct. It closes the exit, so stolen data cannot leave.
- **C** is wrong. It can be persuaded otherwise.
- **D** is wrong. Larger models can be attacked too.

## Question 17: A

*Why should an agent act with the user's own permissions instead of a powerful service account?*

Use delegated, short-lived, narrowly scoped tokens that the model never sees.

- **A** is correct. Existing access rules stay effective.
- **B** is wrong. They should never see passwords.
- **C** is wrong. Risky actions still need them.
- **D** is wrong. Speed is not the reason.

## Question 18: B

*How should you primarily judge whether an agent completed "change the delivery address of order 55"?*

Add trajectory rules as safety limits, for example "never cancels an order".

- **A** is wrong. Agents sometimes claim success wrongly.
- **B** is correct. The end state is the objective.
- **C** is wrong. This measures cost, not success.
- **D** is wrong. Valid paths may differ.

## Question 19: B

*Agent A succeeds in 80% of tasks and B in 78%. Over 8 repeated runs of each task, A solves 35% of tasks every time and B solves 70% every time. Which is better for unattended use?*

Report success over repeated runs, not only single-run averages.

- **A** is wrong. The average hides instability on individual tasks.
- **B** is correct. Users meet the same task repeatedly and need reliability.
- **C** is wrong. Consistency is already decisive for unattended use.
- **D** is wrong. Their consistency differs greatly.
