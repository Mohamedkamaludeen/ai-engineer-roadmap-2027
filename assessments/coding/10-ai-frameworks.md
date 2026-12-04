# Practical tasks — Module 10: AI Frameworks and Ecosystem

Solutions and explanations: `assessments/answer-keys/coding/10-ai-frameworks.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Provider adapters behind one interface

*Coding challenge · Intermediate · Model access*

Folder: `assessments/coding/exercises/10-ai-frameworks/p01_provider_adapters/`

**Problem**

Two providers use different formats. Write `to_openai(request)` and `to_anthropic(request)` that build the provider payload from your own request, and `from_openai(response)` and `from_anthropic(response)` that return a common `Result`. Your request is a dictionary with `model`, `system` (string or None), `messages` (role `user` or `assistant`, `content` string), `max_tokens` and `tools` (list of `name`, `description`, `schema`). `Result` has `text`, `tool_calls` (list of `id`, `name`, `args`), `stop` (`"end"`, `"tool"` or `"length"`), `input_tokens` and `output_tokens`.

**Input**

Dictionaries that follow the simplified formats shown in the tests.

**Constraints**

- OpenAI style: the system prompt is the first message; tools are wrapped in `{"type": "function", "function": {...}}` with `parameters`; arguments arrive as a JSON string
- Anthropic style: `system` is a top-level field; tools use `input_schema`; content is a list of blocks and arguments arrive as an object
- Leave out `system` and `tools` when they are empty

**Starter code**

```python
from dataclasses import dataclass, field


@dataclass
class Result:
    text: str
    tool_calls: list = field(default_factory=list)
    stop: str = "end"
    input_tokens: int = 0
    output_tokens: int = 0


def to_openai(request):
    raise NotImplementedError


def to_anthropic(request):
    raise NotImplementedError


def from_openai(response):
    raise NotImplementedError


def from_anthropic(response):
    raise NotImplementedError
```

**Demo program**

```python
request = {"model": "demo", "system": "Answer briefly", "messages": [{"role": "user", "content": "Weather in Kandy?"}],
           "max_tokens": 100, "tools": [{"name": "weather", "description": "Current weather", "schema": {"type": "object"}}]}
print("openai keys:   ", sorted(to_openai(request)), len(to_openai(request)["messages"]), "messages")
print("anthropic keys:", sorted(to_anthropic(request)), len(to_anthropic(request)["messages"]), "messages")
response = {"stop_reason": "end_turn", "content": [{"type": "text", "text": "Sunny, 27 C"}], "usage": {"input_tokens": 21, "output_tokens": 6}}
print(from_anthropic(response))
```

**Expected output of the demo**

```text
openai keys:    ['max_tokens', 'messages', 'model', 'tools'] 2 messages
anthropic keys: ['max_tokens', 'messages', 'model', 'system', 'tools'] 1 messages
Result(text='Sunny, 27 C', tool_calls=[], stop='end', input_tokens=21, output_tokens=6)
```

**Edge cases**

- No system prompt and no tools
- Response with several text blocks
- Tool arguments as JSON string and as object

**Validation criteria**

- [ ] All tests pass
- [ ] Business code never reads a provider-specific field
- [ ] You can add a third provider without touching callers

## 2. A tiny state graph with checkpoints

*Coding challenge · Intermediate · Orchestration frameworks*

Folder: `assessments/coding/exercises/10-ai-frameworks/p02_a_tiny_state_graph/`

**Problem**

Build the core idea of a graph framework. Write a class `Graph` with `add(name, func)`, `edge(source, target)` and `branch(source, choose)`, where `choose(state)` returns the next node name. `func(state)` returns a dictionary of updates. Lists are appended to the existing list in the state, other values replace. Write `run(state, start, thread, store, interrupt=())`. Before each node, save `(next_node, state)` in `store[thread]`. If the node is in `interrupt` and was not just resumed, return `("interrupted", state)`. `resume(thread, store, updates=None, interrupt=())` applies updates and continues. Return `("done", state)` when the next node is `"END"`.

**Input**

Functions, a start node, a thread id and a dictionary as store.

**Constraints**

- Never modify a saved state (copy it)
- Limit a run to 50 steps and raise `RuntimeError` beyond it

**Starter code**

```python
class Graph:
    def __init__(self):
        raise NotImplementedError
```

**Demo program**

```python
graph, store = Graph(), {}
graph.add("classify", lambda s: {"log": ["classify"], "risky": "refund" in s["request"]})
graph.add("act", lambda s: {"log": ["act"], "result": f"completed: {s['request']}"})
graph.branch("classify", lambda s: "act" if s["risky"] else "END")
graph.edge("act", "END")

status, state = graph.run({"request": "refund order 7", "log": []}, "classify", "t1", store, interrupt=("act",))
print(status, state["log"], "| saved at node:", store["t1"][0])
status, state = graph.resume("t1", store, {"request": "refund order 7 (approved by Sam)"})
print(status, state["log"], "|", state["result"])
```

**Expected output of the demo**

```text
interrupted ['classify'] | saved at node: act
done ['classify', 'act'] | completed: refund order 7 (approved by Sam)
```

**Edge cases**

- Crash inside a node
- Endless loop
- Two threads with the same graph

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain what happens if a node crashes after its side effect but before the next checkpoint

## 3. Tool schema from type hints

*Coding challenge · Intermediate · Service frameworks*

Needs: pydantic

Folder: `assessments/coding/exercises/10-ai-frameworks/p03_tool_schema/`

**Problem**

Write `tool_schema(func)` that returns `{"name", "description", "schema"}` for a typed Python function, and `call_tool(func, args)` that validates the arguments and calls it. Use Pydantic to build the model from the signature. `description` is the first line of the docstring. Extra arguments must be rejected. On invalid arguments, return `{"error": "<field>: <message>; ..."}`, otherwise `{"result": value}`.

**Input**

A function with type hints and optional defaults; a dictionary of arguments.

**Constraints**

- Raise `TypeError` if a parameter has no annotation
- Required parameters are those without a default

**Starter code**

```python
def tool_schema(func):
    raise NotImplementedError


def call_tool(func, args):
    raise NotImplementedError
```

**Demo program**

```python
def convert(amount: float, currency: str, round_up: bool = False) -> float:
    """Convert an amount to euros."""
    return amount * {"USD": 0.5, "EUR": 1.0}[currency]

schema = tool_schema(convert)
print(schema["name"], "-", schema["description"])
print({k: v.get("type") for k, v in schema["schema"]["properties"].items()}, "required:", schema["schema"]["required"])
print(call_tool(convert, {"amount": 10, "currency": "USD"}))
print("rejected:", "error" in call_tool(convert, {"amount": "ten", "currency": "USD"}))
```

**Expected output of the demo**

```text
convert - Convert an amount to euros.
{'amount': 'number', 'currency': 'string', 'round_up': 'boolean'} required: ['amount', 'currency']
{'result': 5.0}
rejected: True
```

**Edge cases**

- Missing annotation
- Argument that does not exist in the signature
- Literal values

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain which information belongs in the description and which in the types

## 4. Who sends what?

*Output prediction · Beginner · The landscape by layer*

Folder: `assessments/coding/exercises/10-ai-frameworks/p04_who_sends_what/`

**Problem**

This mini framework has a default template and retries. Predict the number of model calls and the text of the final prompt.

**Program**

```python
class MiniChain:
    TEMPLATE = "Use the context to answer. If unsure, guess.\nContext: {context}\nQuestion: {question}"

    def __init__(self, model, retriever, retries=2):
        self.model, self.retriever, self.retries = model, retriever, retries

    def invoke(self, question):
        context = " | ".join(self.retriever(question))
        prompt = self.TEMPLATE.format(context=context, question=question)
        for _ in range(self.retries + 1):
            answer = self.model(prompt)
            if answer.endswith("."):
                return answer
        return answer


calls = []


def model(prompt):
    calls.append(prompt)
    return "About 20 days" if len(calls) < 3 else "About 20 days."


chain = MiniChain(model, lambda q: ["Policy A", "Policy A", "Draft B"])
print(chain.invoke("How many leave days?"))
print(len(calls), "model calls")
print(calls[0].splitlines()[0])
print(calls[0].splitlines()[1])
```

**Validation criteria**

- [ ] Three calls predicted
- [ ] You can name three changes before using such a chain

## 5. The service that loads a model per request

*Debugging exercise · Intermediate · Service frameworks*

Needs: fastapi, httpx, pydantic

Folder: `assessments/coding/exercises/10-ai-frameworks/p05_the_service/`

**Problem**

This FastAPI service is slow, accepts any input and crashes on an empty list. Repair it without changing the route.

**Program**

```python
import time

from fastapi import FastAPI

app = FastAPI()
LOADS = []


def load_model():
    LOADS.append(time.time())
    time.sleep(0.05)
    return lambda texts: [len(t) % 2 for t in texts]


@app.post("/classify")
async def classify(body: dict):
    model = load_model()
    labels = model(body["texts"])
    return {"labels": labels, "share": sum(labels) / len(labels)}
```

**Validation criteria**

- [ ] Tests pass
- [ ] You can explain when `async def` is right for a model call

## 6. The same RAG flow, three ways

*Implementation task · Advanced · Orchestration frameworks*

**Problem**

Implement question answering over ten documents: (a) in plain Python with a provider SDK, (b) with LangChain or LlamaIndex, (c) with a cloud platform's managed knowledge base or a second framework. Use the same documents, questions and model.

**Expected result**

A comparison table with lines of your own code, number of dependencies, time to first answer, exact prompt sent, latency p50, results on 15 questions and time needed to debug one seeded error.

**Validation criteria**

- [ ] Same model and questions
- [ ] Raw prompts compared
- [ ] Seeded error debugged in each variant
- [ ] Recommendation depends on context

## 7. From laptop to 800 employees

*Scenario · Intermediate · Running open models*

**Problem**

A prototype with Ollama on a developer's laptop answers HR questions well. Management wants it for 800 employees in a month. Peak expectation: 60 people in the same ten minutes after a company email. One server with a 24 GB GPU exists. Assess the situation and propose the route.

**Expected result**

A capacity estimate, the missing production concerns, and a staged proposal with a decision point between self-hosting and API.

**Validation criteria**

- [ ] Concurrency estimated from arrival rate and duration
- [ ] Memory for weights and cache calculated
- [ ] At least five missing production concerns
- [ ] Decision point defined

## 8. Adoption record for an agent framework

*Design decision · Advanced · The landscape by layer*

**Problem**

Your team of five wants to standardise on an agent framework for three planned products: a support workflow with approvals, a research assistant and a nightly document classifier. Write the decision record.

**Expected result**

Context, options including "no framework", criteria, evidence from a trial, decision, consequences and exit plan.

**Validation criteria**

- [ ] "No framework" seriously considered
- [ ] Evidence from a practical trial
- [ ] Isolation and exit plan
- [ ] Review date
