# Practical tasks — Module 07: Generative AI and LLM Fundamentals

Solutions and explanations: `assessments/answer-keys/coding/07-generative-ai-llms.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Sampling: temperature, top-k and top-p

*Coding challenge · Intermediate · Controlling generation*

Folder: `assessments/coding/exercises/07-generative-ai-llms/p01_sampling_temperature/`

**Problem**

Write `distribution(logits, temperature=1.0, top_k=None, top_p=None)` that returns the final probabilities as a list in the original order. Apply temperature first, then top-k, then top-p on the renormalised result, then renormalise. Temperature 0 means greedy: probability 1.0 for the highest logit (lowest index on ties). Write `sample(probs, rng)` that draws an index using `rng.random()` and the cumulative sum.

**Input**

A list of floats; optional settings; a `random.Random` instance.

**Constraints**

- Numerically stable for logits up to 1000
- Top-p keeps the smallest set of most likely tokens whose sum is at least p, and always at least one token
- On equal probabilities prefer the lower index

**Starter code**

```python
import math


def distribution(logits, temperature=1.0, top_k=None, top_p=None):
    raise NotImplementedError


def sample(probs, rng):
    raise NotImplementedError
```

**Demo program**

```python
logits = [2.0, 1.5, 0.5, -1.0]
show = lambda p: [round(x, 3) for x in p]
print("t=0.2     ", show(distribution(logits, 0.2)))
print("t=1.0     ", show(distribution(logits)))
print("t=2.0     ", show(distribution(logits, 2.0)))
print("top_k=2   ", show(distribution(logits, top_k=2)))
print("top_p=0.6 ", show(distribution(logits, top_p=0.6)))
```

**Expected output of the demo**

```text
t=0.2      [0.924, 0.076, 0.001, 0.0]
t=1.0      [0.532, 0.323, 0.119, 0.026]
t=2.0      [0.404, 0.315, 0.191, 0.09]
top_k=2    [0.622, 0.378, 0.0, 0.0]
top_p=0.6  [0.622, 0.378, 0.0, 0.0]
```

**Edge cases**

- Temperature 0
- top_p smaller than the largest probability
- Very large logits

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain why a high temperature with no top-p can produce nonsense

## 2. LLM cost and capacity calculator

*Coding challenge · Intermediate · Choosing and hosting models*

Folder: `assessments/coding/exercises/07-generative-ai-llms/p02_llm_cost/`

**Problem**

Write `monthly_cost(requests, input_tokens, output_tokens, price_in, price_out, cached_fraction=0.0, cached_discount=0.9, retry_rate=0.0)`. Prices are per million tokens. The cached fraction of input tokens is billed at `price_in × (1 − cached_discount)`. A `retry_rate` of 0.1 means 10% more calls. Round to 2 decimals. Write `kv_cache_gb(layers, kv_heads, head_dim, tokens, batch, bytes_per_value=2)` in GB (10⁹ bytes), rounded to 3 decimals. Write `weights_gb(billions, bits)` rounded to 1 decimal.

**Input**

Numbers as described.

**Constraints**

- Raise `ValueError` for fractions outside 0–1

**Starter code**

```python
def monthly_cost(requests, input_tokens, output_tokens, price_in, price_out,
                 cached_fraction=0.0, cached_discount=0.9, retry_rate=0.0):
    raise NotImplementedError


def kv_cache_gb(layers, kv_heads, head_dim, tokens, batch, bytes_per_value=2):
    raise NotImplementedError


def weights_gb(billions, bits):
    raise NotImplementedError
```

**Demo program**

```python
base = dict(requests=500_000, input_tokens=3000, output_tokens=250, price_in=0.5, price_out=2.0)
print("no caching      ", monthly_cost(**base))
print("80% cached input", monthly_cost(**base, cached_fraction=0.8))
print("half the output ", monthly_cost(**{**base, "output_tokens": 125}))
print("8B weights      ", weights_gb(8, 16), "GB at 16-bit,", weights_gb(8, 4), "GB at 4-bit")
print("KV cache        ", kv_cache_gb(32, 8, 128, 4000, 50), "GB for 50 sequences of 4000 tokens")
```

**Expected output of the demo**

```text
no caching       1000.0
80% cached input 460.0
half the output  875.0
8B weights       16.0 GB at 16-bit, 4.0 GB at 4-bit
KV cache         26.214 GB for 50 sequences of 4000 tokens
```

**Edge cases**

- Fraction outside 0–1
- Zero requests

**Validation criteria**

- [ ] All tests pass
- [ ] You can estimate the first demo line mentally within 10%

## 3. Context window manager

*Coding challenge · Intermediate · Controlling generation*

Folder: `assessments/coding/exercises/07-generative-ai-llms/p03_context_window/`

**Problem**

Write `fit_messages(messages, budget, count)` where `messages` is a list of `{"role", "content"}` dictionaries and `count` is a function from text to token count. Always keep every system message and the final message. Then add earlier messages from newest to oldest while they fit. A `tool` message must be kept or dropped together with the message directly before it. Return the kept messages in original order. Raise `ValueError` if the mandatory messages exceed the budget.

**Input**

A message list, an integer budget and a counting function.

**Constraints**

- Stop at the first unit that does not fit, so that history has no gaps
- Do not modify the input
- Treat consecutive tool messages after one assistant message as a single unit

**Starter code**

```python
def fit_messages(messages, budget, count):
    raise NotImplementedError
```

**Demo program**

```python
words = lambda text: len(text.split())
chat = [
    {"role": "system", "content": "You are a concise travel assistant"},
    {"role": "user", "content": "Find flights from Colombo to Riyadh next week please"},
    {"role": "assistant", "content": "searching flights"},
    {"role": "tool", "content": "UL265 06:30 direct 4h50 price 310"},
    {"role": "assistant", "content": "The best option is UL265 at 06:30"},
    {"role": "user", "content": "Is baggage included"},
]
for budget in (12, 20, 30, 60):
    print(budget, [m["role"] for m in fit_messages(chat, budget, words)])
```

**Expected output of the demo**

```text
12 ['system', 'user']
20 ['system', 'assistant', 'user']
30 ['system', 'assistant', 'tool', 'assistant', 'user']
60 ['system', 'user', 'assistant', 'tool', 'assistant', 'user']
```

**Edge cases**

- Tool results larger than the budget
- Mandatory messages too large
- Empty list

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain where output tokens must be reserved

## 4. Greedy decoding from a toy model

*Output prediction · Intermediate · From text to assistant*

Folder: `assessments/coding/exercises/07-generative-ai-llms/p04_greedy_decoding/`

**Problem**

This toy language model uses bigram counts. Predict the greedy output, the sampled outputs' possible first words, and why the second greedy run never stops by itself.

**Program**

```python
from collections import Counter, defaultdict

text = "the cat sat on the mat . the cat ate the fish . the dog sat on the cat ."
words = text.split()
table = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    table[a][b] += 1


def greedy(start, limit, stop=None):
    out = [start]
    while len(out) < limit:
        nxt = table[out[-1]].most_common(1)[0][0]
        if nxt == stop:
            break
        out.append(nxt)
    return " ".join(out)


print(dict(table["the"]))
print(greedy("the", 8, stop="."))
print(greedy("dog", 12))
probability = table["the"]["cat"] / sum(table["the"].values())
print(round(probability, 3))
```

**Validation criteria**

- [ ] You predicted the loop
- [ ] You can relate stop tokens and max tokens to this example

## 5. The budget alert that never fired

*Debugging exercise · Intermediate · Choosing and hosting models*

Folder: `assessments/coding/exercises/07-generative-ai-llms/p05_the_budget_alert/`

**Problem**

A cost guard should block requests after a monthly budget of 50.00 is spent. In production, the company spent 600. Find the three defects.

**Program**

```python
class CostGuard:
    def __init__(self, budget, price_in, price_out):
        self.budget, self.price_in, self.price_out = budget, price_in, price_out
        self.spent = 0

    def allow(self):
        return self.spent <= self.budget

    def record(self, usage):
        cost = usage["input"] * self.price_in + usage["output"] * self.price_in
        self.spent = cost / 1_000_000


if __name__ == "__main__":
    guard = CostGuard(50.0, price_in=1.0, price_out=5.0)
    calls = 0
    while guard.allow() and calls < 100_000:
        guard.record({"input": 2000, "output": 800, "reasoning": 1200})
        calls += 1
    print(calls)
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can describe how to make the guard safe with several server instances

## 6. Measure randomness

*Implementation task · Intermediate · Controlling generation*

**Problem**

Choose one factual, one extraction and one creative prompt. Run each 20 times at temperature 0, 0.7 and 1.2 (or the settings your model supports). Report distinct outputs, schema validity for the extraction, average output length, and time to first token.

**Expected result**

A table with nine rows and a paragraph per prompt that recommends settings. Exact text will vary between runs; the pattern should not.

**Validation criteria**

- [ ] 20 runs per cell
- [ ] Validity checked by code, not by eye
- [ ] Model version recorded
- [ ] Acceptable range stated for each task

## 7. Model migration under pressure

*Scenario · Advanced · Choosing and hosting models*

**Problem**

Your document assistant uses a pinned model that will be shut down in 60 days. The successor is 40% cheaper but refuses more often, formats dates differently and is better at tables. You have 35 saved test cases, no monitoring of answer quality and three enterprise customers with contracts. Plan the migration.

**Expected result**

A time-boxed plan with evaluation, adaptation, controlled release, customer communication and rollback limits.

**Validation criteria**

- [ ] Evaluation set expanded first
- [ ] Deterministic parts moved to code
- [ ] Staged rollout with a rollback limit
- [ ] A long-term measure against the next deprecation

## 8. API, managed endpoint or self-hosted?

*Design decision · Intermediate · Choosing and hosting models*

**Problem**

A hospital group wants to summarise 4,000 clinical letters a day in two languages. Data must stay in the country. The team has strong Kubernetes skills and no GPU experience. Choose a hosting model and justify it with rough numbers.

**Expected result**

A comparison of three options on data protection, cost, quality, skills and time, with a decision and the condition that would change it.

**Validation criteria**

- [ ] Daily tokens estimated
- [ ] Residency and retention addressed
- [ ] Human approval for clinical text
- [ ] Trigger for revisiting the decision
