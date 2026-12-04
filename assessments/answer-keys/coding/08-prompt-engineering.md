# Solutions — Module 08: Prompt Engineering and LLM Application Development

## 1. Extract, validate and repair

*Coding challenge*

**Reference solution**

````python
import re
from typing import Literal

from pydantic import BaseModel, Field, ValidationError, model_validator


class ExtractionError(Exception):
    pass


class Item(BaseModel):
    description: str
    amount: float


class Invoice(BaseModel):
    number: str = Field(min_length=1)
    currency: Literal["EUR", "USD", "GBP"]
    items: list[Item] = Field(min_length=1)
    total: float = Field(ge=0)

    @model_validator(mode="after")
    def items_match_total(self):
        difference = abs(sum(i.amount for i in self.items) - self.total)
        if difference > 0.01:
            raise ValueError(f"line items differ from total by {difference:.2f}")
        return self


SYSTEM = (
    "Extract the invoice as JSON with keys number, currency (EUR, USD or GBP), "
    "items (list of description and amount) and total. Reply with JSON only."
)


def _strip_fences(answer):
    match = re.search(r"```(?:json)?\s*(.*?)```", answer, re.DOTALL)
    return (match.group(1) if match else answer).strip()


def extract(call_model, text, max_repairs=1) -> Invoice:
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"<invoice>\n{text}\n</invoice>"},
    ]
    error = None
    for _ in range(max_repairs + 1):
        answer = call_model(messages)
        try:
            return Invoice.model_validate_json(_strip_fences(answer))
        except ValidationError as exc:
            error = "; ".join(e["msg"] for e in exc.errors())
            messages = messages + [
                {"role": "assistant", "content": answer},
                {"role": "user", "content": f"The JSON was rejected: {error}. Return corrected JSON only."},
            ]
    raise ExtractionError(error)
````

**Explanation**

The validator encodes a rule that a JSON schema cannot express. The repair message includes the concrete reason, which gives the model a real chance to fix it. The limit and the typed exception keep cost and behaviour predictable. With a real model, the exact text differs, but these tests stay valid.

## 2. A safe tool-calling loop

*Coding challenge*

**Reference solution**

```python
import json
from dataclasses import dataclass
from typing import Callable


@dataclass
class Tool:
    func: Callable
    params: dict
    confirm: bool = False


def _problem(tool, name, args):
    if tool is None:
        return f"unknown tool '{name}'"
    missing = sorted(set(tool.params) - set(args))
    extra = sorted(set(args) - set(tool.params))
    if missing or extra:
        return f"missing arguments {missing}, unexpected arguments {extra}"
    for key, expected in tool.params.items():
        if type(args[key]) is not expected:
            return f"argument '{key}' must be {expected.__name__}"
    return None


def run(model, tools, messages, user, max_steps=5):
    history = list(messages)
    for _ in range(max_steps):
        reply = model(history)
        if "tool_calls" not in reply:
            return {"status": "done", "text": reply["text"]}
        calls = reply["tool_calls"]
        history.append({"role": "assistant", "tool_calls": calls})
        for call in calls:
            tool = tools.get(call["name"])
            problem = _problem(tool, call["name"], call["args"])
            if problem is None and tool.confirm:
                return {"status": "needs_confirmation", "call": call}
        for call in calls:
            tool = tools.get(call["name"])
            problem = _problem(tool, call["name"], call["args"])
            if problem:
                content = f"ERROR: {problem}"
            else:
                try:
                    content = json.dumps(tool.func(user, **call["args"]))
                except Exception as exc:
                    content = f"ERROR: {type(exc).__name__}: {exc}"
            history.append({"role": "tool", "id": call["id"], "content": content})
    return {"status": "max_steps"}
```

**Explanation**

Errors go back to the model as information, so it can correct a typing mistake, as the demo shows. Confirmation is checked for the whole group before anything runs, so a batch is never half executed. Identity comes from the session, so even a successful injection cannot read another user's order.

## 3. Fallback with a shared deadline

*Coding challenge*

**Reference solution**

```python
import asyncio


class Retryable(Exception):
    pass


class Fatal(Exception):
    pass


class AllFailed(Exception):
    pass


async def ask(providers, prompt, deadline, attempts=2):
    loop = asyncio.get_running_loop()
    end = loop.time() + deadline
    errors = []
    for position, (name, call) in enumerate(providers):
        for attempt in range(attempts):
            remaining = end - loop.time()
            if remaining <= 0:
                raise AllFailed(errors)
            left = (attempts - attempt) + attempts * (len(providers) - position - 1)
            try:
                return name, await asyncio.wait_for(call(prompt), remaining / left)
            except (Retryable, TimeoutError) as exc:
                errors.append((name, type(exc).__name__))
            except Fatal as exc:
                errors.append((name, type(exc).__name__))
                break
    raise AllFailed(errors)
```

**Explanation**

Dividing the remaining time by the attempts that are left guarantees that a hanging primary cannot use up the fallback's time. Cancelling through `wait_for` also closes the underlying request when the client supports it. In production, add jittered waiting, a circuit breaker and metrics for each attempt.

## 4. Template and cache key traps

*Output prediction*

**Output**

```text
Summarise for managers. Example output: {"score": 1}
2
True
False
True
```

**Explanation**

Doubled braces become single braces in the output. The document contains the closing tag, so the prompt has two and the text after the first looks as if it were outside the document; delimiters in data must be escaped or randomised, and even then they are no security boundary. `format` does not expand braces inside the inserted value. JSON keys are serialised in insertion order, so equal requests give different cache keys unless you sort them.

## 5. The cache that leaks and never hits

*Debugging exercise*

**Reference solution**

```python
import hashlib
import json
import time


class ResponseCache:
    FIELDS = ("tenant", "user", "model", "prompt_version", "params", "prompt")

    def __init__(self, ttl=60, clock=time.monotonic):
        self.store, self.ttl, self.clock = {}, ttl, clock

    def key(self, request):
        relevant = {name: request.get(name) for name in self.FIELDS}
        return hashlib.sha256(json.dumps(relevant, sort_keys=True).encode()).hexdigest()

    def get(self, request):
        entry = self.store.get(self.key(request))
        if entry is None:
            return None
        expires, answer = entry
        if self.clock() >= expires:
            del self.store[self.key(request)]
            return None
        return answer

    def put(self, request, answer):
        self.store[self.key(request)] = (self.clock() + self.ttl, answer)


if __name__ == "__main__":
    cache = ResponseCache()
    cache.put({"prompt": "My balance?", "tenant": "a", "model": "m1"}, "A has 100")
    print("tenant a:", cache.get({"prompt": "My balance?", "tenant": "a", "model": "m1"}))
    print("tenant b:", cache.get({"prompt": "My balance?", "tenant": "b", "model": "m1"}))
```

**Output of the corrected program**

```text
tenant a: A has 100
tenant b: None
```

**Explanation**

1. Storing under the bare prompt ignores tenant, model, prompt version and parameters, which leaks answers. 2. The time in the key makes each second a new key, so the intended cache never hits. 3. The TTL is stored and never applied. 4. `or` treats an empty cached answer as a miss. Permission scope must be part of the key, and highly personal answers are better not cached at all.

## 6. Prompt regression suite

*Implementation task*

**Model answer**

Structure: `cases.jsonl`, `prompts/v1.md`, `prompts/v2.md`, `run_eval.py`. Each case has `id`, `critical`, `input`, `must_include`, `must_not_include` and optionally `schema`. The runner calls the model through one function that can be replaced by a fake for testing the runner itself. Checks normalise case and whitespace. Results are saved with prompt hash, model version, parameters, latency and token usage. The comparison lists improved and worsened cases separately, because an unchanged average can hide trades. Keep a subset under a minute for every commit.

**Explanation**

Repetition turns flakiness into a measured rate. Separating critical cases prevents a good average from hiding an unacceptable failure.

## 7. The outage that looked like success

*Scenario*

**Model answer**

The metric counted HTTP 200 as success. Correctness, language, schema validity and tool use were not measured, so the system failed silently. Changes: 1. Evaluate each fallback with the same regression set, including language, format and tool cases, and block the configuration if it does not reach a minimum. 2. Declare capabilities per model; a request that needs tools may only fall back to a model with tested tool support, otherwise show an honest message such as "Order status is unavailable right now" with a link to the order page. 3. Validate structure on every response before it reaches the app. 4. Keep order status out of free text: render it from tool data. 5. Add service indicators: share of valid structured responses, tool success rate, language match and fallback share, with alerts. 6. Route a small percentage of normal traffic or a daily test to the fallback so that it is exercised. Contact affected customers who received invented statuses.

**Explanation**

A wrong answer can be worse than an error message. Degradation must be designed per capability, not per endpoint.

## 8. Context plan for a support assistant

*Design decision*

**Model answer**

Stable prefix for caching: role and rules with a condensed policy (1,200) and style (250), then tool definitions, reduced to the tools relevant to support (1,400). Then variable parts: customer profile with only needed fields (200), structured state of the case, meaning product, problem, steps tried and promises made (250), retrieved manual passages with source labels (3,500), and up to two similar past tickets as summaries (500). Finally recent chat turns in full (2,500), with older turns only in the structured state, and the current question last. The total is about 9,800, which leaves a reserve. The full policy is retrieved by section when the topic needs it. Overflow rules: first remove similar tickets, then reduce manual passages, never rules or the current question. Personal data that is not needed is left out. Log the composition of each request so that the budget can be tuned by ablation.

**Explanation**

The plan treats tokens as a scarce resource with owners and priorities. Structured state preserves promises better than a long transcript.
