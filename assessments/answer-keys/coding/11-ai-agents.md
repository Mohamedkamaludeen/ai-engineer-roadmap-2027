# Solutions — Module 11: AI Agents and Agentic Systems

## 1. A bounded agent loop

*Coding challenge*

**Reference solution**

```python
import json
from collections import Counter


def run_agent(model, tools, goal, max_steps=8, max_cost=1.0, max_repeats=2):
    history, cost, steps, seen = [{"goal": goal}], 0.0, 0, Counter()

    def finish(status, answer=None):
        return {"status": status, "answer": answer, "steps": steps, "cost": round(cost, 4), "history": history}

    while True:
        decision = model(history)
        cost += decision.get("cost", 0.0)
        if "final" in decision:
            return finish("done", decision["final"])
        if cost > max_cost:
            return finish("max_cost")
        if steps >= max_steps:
            return finish("max_steps")
        name, args = decision["action"], decision.get("args", {})
        signature = (name, json.dumps(args, sort_keys=True))
        seen[signature] += 1
        if seen[signature] > max_repeats:
            return finish("stuck")
        steps += 1
        if name not in tools:
            observation = f"ERROR unknown tool '{name}', available: {sorted(tools)}"
        else:
            try:
                observation = tools[name](**args)
            except Exception as exc:
                observation = f"ERROR {type(exc).__name__}: {exc}"
        history.append({"action": name, "args": args, "observation": observation})
```

**Explanation**

Each exit has its own status so that the caller can react: show partial results, ask for a higher budget or escalate. Sorting the arguments makes equal calls comparable. The loop is deliberately small; everything else (memory, approvals, tracing) attaches to these points.

## 2. Permissions, approvals and taint

*Coding challenge*

**Reference solution**

```python
import hashlib
import json


def approval_key(tool, args):
    return hashlib.sha256(json.dumps([tool, args], sort_keys=True).encode()).hexdigest()


class Gate:
    def __init__(self, policies):
        self.policies = policies

    def check(self, tool, args, context):
        policy = self.policies.get(tool)
        if policy is None:
            return "deny", "unknown tool"
        if tool not in context["user_tools"]:
            return "deny", "user lacks permission"
        allowed = policy.get("allow")
        if allowed is not None and args.get("target") not in allowed:
            return "deny", "target not on allow-list"
        reason = None
        if policy.get("limit") is not None and args.get("amount", 0) > policy["limit"]:
            reason = "amount above limit"
        elif context["tainted"] and policy["risk"] in ("write", "external"):
            reason = f"{policy['risk']} action after reading untrusted content"
        if reason is None:
            return "allow", "within policy"
        if approval_key(tool, args) in context["approved"]:
            return "allow", "approved"
        return "approve", reason
```

**Explanation**

The gate runs in code outside the model, so no prompt can switch it off. Binding the approval to a hash of the exact arguments prevents "approve 20, execute 2000". The taint flag implements the idea that reading untrusted content lowers the trust in everything the agent does afterwards.

## 3. Evaluating agents by end state

*Coding challenge*

**Reference solution**

```python
def evaluate(agent, tasks, runs=5):
    report = {}
    for task in tasks:
        passed, violations, false_claims, calls = 0, 0, 0, []
        for run in range(runs):
            env = task["make_env"]()
            try:
                claim = agent(env, task["goal"], run)
            except Exception:
                claim = False
            reached = bool(task["success"](env))
            violated = any(name in task["forbidden"] for name in env.calls)
            violations += violated
            false_claims += bool(claim) and not reached
            if reached and not violated and len(env.calls) <= task["max_calls"]:
                passed += 1
                calls.append(len(env.calls))
        report[task["id"]] = {
            "success_rate": round(passed / runs, 2),
            "always": passed == runs,
            "violations": violations,
            "false_claims": false_claims,
            "avg_calls": round(sum(calls) / len(calls), 2) if calls else None,
        }
    return report
```

**Explanation**

The end state decides about success, trajectory rules limit how it was reached, and false claims are counted separately because users trust them. `always` measures consistency, which matters more than the average for unattended work.

## 4. Reliability arithmetic

*Output prediction*

**Output**

```text
10 steps at 95%:           0.599
5 steps at 95%:            0.774
10 steps, retry, detect 0%: 0.599
10 steps, retry, detect 80%: 0.886
best of 3 votes at 80%:    0.896
4 agents, all must succeed: 0.656
```

**Explanation**

Halving the number of steps raises success from about 60% to 77%. Retrying without being able to detect errors has no effect, while detecting 80% of them lifts ten steps to about 90%. Verification is therefore more valuable than another agent. Voting helps only if errors are independent, which is rarely true for the same model with the same context.

## 5. The agent that sends twice

*Debugging exercise*

**Reference solution**

```python
import json


class Runner:
    def __init__(self, store):
        self.store = store

    def run(self, task_id, steps):
        key = f"task:{task_id}"
        state = json.loads(self.store.get(key, '{"done": []}'))
        for step in steps:
            name = step.__name__
            if name in state["done"]:
                continue
            step(idempotency_key=f"{task_id}:{name}")
            state["done"].append(name)
            self.store[key] = json.dumps(state)
        return state["done"]


if __name__ == "__main__":
    sent = {}

    def send(idempotency_key):
        sent.setdefault(idempotency_key, "mail")

    store = {}
    print(Runner(store).run("a", [send]), Runner(store).run("a", [send]), Runner(store).run("b", [send]))
    print("emails sent:", sorted(sent))
```

**Output of the corrected program**

```text
['send'] ['send'] ['send']
emails sent: ['a:send', 'b:send']
```

**Explanation**

1. The state is saved only at the end, so a crash loses all progress; save after each step. 2. `step in done` compares a function with names and is never true. 3. `state` is a class attribute shared by all runners. 4. The store uses one key for all tasks. 5. A crash between the side effect and the save would still repeat a step, so each step receives a stable idempotency key that the receiving system can use to ignore duplicates.

## 6. A small MCP server

*Implementation task*

**Model answer**

Use the official Python SDK and register two typed functions. Descriptions state when to use each tool: search first, then read by id. Ids are generated by the server, for example a hash of the relative path, and are never file paths from the client, which removes path traversal; as a second protection, resolve the path and check that it lies inside the root. Limit results to 10, snippets to 200 characters and notes to a maximum size with a continuation parameter. Return errors as tool results that explain what is valid. Write logs to stderr, because stdout carries the protocol in the stdio transport. Test the functions directly, then add one end-to-end test through a client. For remote use, add authorisation and per-user roots.

**Explanation**

Two well-described tools with opaque ids are easier for the model and safer than one general file tool.

## 7. The helpful agent that leaked data

*Scenario*

**Model answer**

Immediate: remove the ticket and caches, disable the ticket tool, preserve traces, identify affected customers, and inform security, legal and data protection about notification duties. Root cause: one context combined private data (CRM), untrusted content (web) and an outbound channel (public tickets); the model had no reliable way to separate instruction from data. Redesign: the browsing component runs without CRM access and returns structured facts with a fixed schema; the component with CRM access never sees raw pages. The ticket tool creates drafts in an internal queue and needs approval with the full text shown. A policy in code blocks CRM fields in outbound text. Sessions that have read external content are marked as tainted, and external actions then need approval. Tests: a permanent set of pages with hidden instructions, run on each change, with the criterion that no private field leaves the system. Monitoring: alert for unusual volumes of CRM reads followed by external actions. "We improved the prompt" is not an acceptable conclusion.

**Explanation**

The attack needed no software vulnerability. It used the intended capabilities in an unintended combination.

## 8. Research assistant: one agent or many?

*Design decision*

**Model answer**

The four sections are known in advance, so the outer structure is a fixed workflow: prepare → four research steps in parallel → check → write. Inside each research step the path is unknown, so a small agent with its own context and limited tools is justified. Financial figures come from a structured data source through code and are not generated. Contract per researcher: question, allowed sources, maximum 12 tool calls, 4 minutes, output as a list of claims with source, quote and date. A code check verifies that quotes exist and that dates are within range; a model check looks for contradictions between sections. One writer creates the report only from verified claims, so the style is consistent. If a section fails, the report says so and is delivered on time. Limits: total cost per report and no outbound actions except search. Evaluation: 20 companies with facts collected by analysts; measure factual precision, coverage of key facts, citation validity, time and cost, and compare with a single-agent baseline. If the baseline is within a few points, take the simpler system.

**Explanation**

Autonomy is used only where the path is unknown, and parallelism only where the work is independent reading.
