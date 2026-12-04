# Solutions — Module 10: AI Frameworks and Ecosystem

## 1. Provider adapters behind one interface

*Coding challenge*

**Reference solution**

```python
import json
from dataclasses import dataclass, field


@dataclass
class Result:
    text: str
    tool_calls: list = field(default_factory=list)
    stop: str = "end"
    input_tokens: int = 0
    output_tokens: int = 0


def to_openai(request):
    messages = list(request["messages"])
    if request.get("system"):
        messages = [{"role": "system", "content": request["system"]}] + messages
    payload = {"model": request["model"], "messages": messages, "max_tokens": request["max_tokens"]}
    if request.get("tools"):
        payload["tools"] = [
            {"type": "function", "function": {
                "name": t["name"], "description": t["description"], "parameters": t["schema"]}}
            for t in request["tools"]
        ]
    return payload


def to_anthropic(request):
    payload = {"model": request["model"], "messages": list(request["messages"]), "max_tokens": request["max_tokens"]}
    if request.get("system"):
        payload["system"] = request["system"]
    if request.get("tools"):
        payload["tools"] = [
            {"name": t["name"], "description": t["description"], "input_schema": t["schema"]}
            for t in request["tools"]
        ]
    return payload


def from_openai(response):
    choice = response["choices"][0]
    message = choice["message"]
    calls = [
        {"id": c["id"], "name": c["function"]["name"], "args": json.loads(c["function"]["arguments"])}
        for c in message.get("tool_calls") or []
    ]
    stop = {"stop": "end", "tool_calls": "tool", "length": "length"}[choice["finish_reason"]]
    usage = response["usage"]
    return Result(message.get("content") or "", calls, stop, usage["prompt_tokens"], usage["completion_tokens"])


def from_anthropic(response):
    blocks = response["content"]
    text = "".join(b["text"] for b in blocks if b["type"] == "text")
    calls = [{"id": b["id"], "name": b["name"], "args": b["input"]} for b in blocks if b["type"] == "tool_use"]
    stop = {"end_turn": "end", "stop_sequence": "end", "tool_use": "tool", "max_tokens": "length"}[response["stop_reason"]]
    return Result(text, calls, stop, response["usage"]["input_tokens"], response["usage"]["output_tokens"])
```

**Explanation**

The adapters contain all provider knowledge. The rest of the application sees one request and one result type, so a provider change is a configuration change plus an evaluation. The formats here are simplified; real responses have more fields, which your contract tests should cover.

## 2. A tiny state graph with checkpoints

*Coding challenge*

**Reference solution**

```python
import copy


class Graph:
    def __init__(self):
        self.nodes, self.routes = {}, {}

    def add(self, name, func):
        self.nodes[name] = func

    def edge(self, source, target):
        self.routes[source] = lambda state: target

    def branch(self, source, choose):
        self.routes[source] = choose

    @staticmethod
    def merge(state, updates):
        new = copy.deepcopy(state)
        for key, value in (updates or {}).items():
            if isinstance(value, list) and isinstance(new.get(key), list):
                new[key] = new[key] + value
            else:
                new[key] = value
        return new

    def run(self, state, start, thread, store, interrupt=(), _resumed=False):
        node = start
        for _ in range(50):
            store[thread] = (node, copy.deepcopy(state))
            if node == "END":
                return "done", state
            if node in interrupt and not _resumed:
                return "interrupted", state
            _resumed = False
            state = self.merge(state, self.nodes[node](state))
            node = self.routes[node](state)
        raise RuntimeError("step limit reached")

    def resume(self, thread, store, updates=None, interrupt=()):
        node, state = store[thread]
        return self.run(self.merge(state, updates), node, thread, store, interrupt, _resumed=True)
```

**Explanation**

Saving the state before each node gives at-least-once execution: a crashed node runs again, finished nodes do not. That is why nodes with side effects need idempotency keys. You have now built the part of LangGraph that matters for production: explicit state, conditional edges, checkpoints and interrupts.

## 3. Tool schema from type hints

*Coding challenge*

**Reference solution**

```python
import inspect

from pydantic import ConfigDict, ValidationError, create_model


def _model(func):
    fields = {}
    for name, parameter in inspect.signature(func, eval_str=True).parameters.items():
        if parameter.annotation is inspect.Parameter.empty:
            raise TypeError(f"parameter '{name}' needs a type hint")
        default = ... if parameter.default is inspect.Parameter.empty else parameter.default
        fields[name] = (parameter.annotation, default)
    return create_model(func.__name__, __config__=ConfigDict(extra="forbid"), **fields)


def tool_schema(func):
    description = (inspect.getdoc(func) or "").split("\n")[0]
    return {"name": func.__name__, "description": description, "schema": _model(func).model_json_schema()}


def call_tool(func, args):
    try:
        values = _model(func).model_validate(args)
    except ValidationError as exc:
        return {"error": "; ".join(f"{'.'.join(map(str, e['loc']))}: {e['msg']}" for e in exc.errors())}
    return {"result": func(**{name: getattr(values, name) for name in type(values).model_fields})}
```

**Explanation**

One signature produces both the schema that the model sees and the validation that protects the function, so they cannot drift apart. This is the mechanism behind the tool decorators of many agent frameworks.

## 4. Who sends what?

*Output prediction*

**Output**

```text
About 20 days.
3 model calls
Use the context to answer. If unsure, guess.
Context: Policy A | Policy A | Draft B
```

**Explanation**

The hidden template tells the model to guess, which explains many "hallucinations" in this application. The output check retries twice only because of a missing full stop, so the cost triples. Duplicate and draft documents are sent without notice. None of this is visible in the calling line, which is why you always inspect raw requests.

## 5. The service that loads a model per request

*Debugging exercise*

**Reference solution**

```python
import time
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Request
from pydantic import BaseModel, Field

LOADS = []


def load_model():
    LOADS.append(time.time())
    time.sleep(0.05)
    return lambda texts: [len(t) % 2 for t in texts]


@asynccontextmanager
async def lifespan(app):
    app.state.model = load_model()
    yield
    app.state.model = None


app = FastAPI(lifespan=lifespan)


class Body(BaseModel):
    texts: list[str] = Field(min_length=1, max_length=100)


class Answer(BaseModel):
    labels: list[int]
    share: float


def get_model(request: Request):
    return request.app.state.model


@app.post("/classify")
def classify(body: Body, model=Depends(get_model)) -> Answer:
    labels = model(body.texts)
    return Answer(labels=labels, share=sum(labels) / len(labels))
```

**Explanation**

1. The model is loaded in each request; load it in the lifespan handler. 2. A plain `dict` body has no validation; a typed model rejects bad input with 422 and limits the batch. 3. Blocking work in an `async def` route stops the event loop; a plain `def` route runs in the thread pool. The dependency also lets tests replace the model with a fake.

## 6. The same RAG flow, three ways

*Implementation task*

**Model answer**

Keep retrieval settings equal: chunk size, number of passages and embedding model. Capture the raw request in all variants. Typical findings: plain Python has slightly more code but the shortest debugging time; the framework is faster for new file types and hides a default prompt; the managed variant has the least code, less control over chunking and the strongest lock-in. Quality differences usually come from defaults for chunking and prompts, not from the framework itself. End with a recommendation by team and product type instead of a winner.

**Explanation**

The exercise gives you first-hand evidence for framework discussions, which is worth more than opinions.

## 7. From laptop to 800 employees

*Scenario*

**Model answer**

Load: 60 users × 3 questions in 600 seconds = 0.3 requests per second. If an answer takes 8 seconds alone, about 2 to 3 requests run at the same time on average, with peaks of perhaps 10. One GPU with vLLM and an 8B model at 16-bit uses about 16 GB, leaving about 6 GB of cache, roughly 12 sequences of 4,000 tokens at 0.5 GB. It is feasible but with little reserve and no redundancy. Missing: authentication, document permissions, evaluation, logging with privacy rules, feedback, an owner for content, updates, and behaviour when the GPU fails. Proposal: week 1, an evaluation set from HR and a comparison of the local model with an approved API; week 2, service with single sign-on, vLLM or API behind one interface; week 3, pilot with 50 people; week 4, load test with the real length distribution and a decision. If the API is allowed for this data, it is the simpler start, and the GPU becomes the fallback.

**Explanation**

The difference between demo and service is mostly not the model. The arithmetic prevents both panic and overconfidence.

## 8. Adoption record for an agent framework

*Design decision*

**Model answer**

Context: only two of the three products need stateful, interruptible flows; the classifier is a batch job with one model call and needs none. Options: plain Python with a queue; a graph framework; an existing workflow engine with model calls as activities. Criteria: durable approvals, visibility of raw prompts, testability without a model, team knowledge, release stability, operating effort. Trial: implement the support flow in each option within two days, crash it in the middle, resume it and debug one wrong answer. Decision (example): the graph framework for the two interactive products, because approvals and streaming were working on the first day; not for the classifier. Guard rails: the framework is imported only in the `orchestration` package, tools and prompts are framework-independent, versions are pinned, and the evaluation runs on each upgrade. Exit plan: tools, prompts, state schema and evaluation stay usable; re-implementing the runner is estimated at two weeks. Review in six months or at a breaking major release.

**Explanation**

A good record makes the decision understandable and reversible. "One framework for everything" was rejected because the third product does not have the problem.
