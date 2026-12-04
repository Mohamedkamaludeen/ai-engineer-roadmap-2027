# Solutions — Module 07: Generative AI and LLM Fundamentals

## 1. Sampling: temperature, top-k and top-p

*Coding challenge*

**Reference solution**

```python
import math


def _normalise(values):
    total = sum(values)
    return [v / total for v in values]


def distribution(logits, temperature=1.0, top_k=None, top_p=None):
    if temperature == 0:
        best = logits.index(max(logits))
        return [1.0 if i == best else 0.0 for i in range(len(logits))]
    scaled = [x / temperature for x in logits]
    top = max(scaled)
    probs = _normalise([math.exp(x - top) for x in scaled])
    order = sorted(range(len(probs)), key=lambda i: (-probs[i], i))
    if top_k is not None:
        keep = set(order[:top_k])
        probs = _normalise([p if i in keep else 0.0 for i, p in enumerate(probs)])
    if top_p is not None:
        keep, mass = set(), 0.0
        for i in order:
            keep.add(i)
            mass += probs[i]
            if mass >= top_p - 1e-12:
                break
        probs = _normalise([p if i in keep else 0.0 for i, p in enumerate(probs)])
    return probs


def sample(probs, rng):
    point, cumulative = rng.random(), 0.0
    for index, p in enumerate(probs):
        cumulative += p
        if point < cumulative:
            return index
    return max(i for i, p in enumerate(probs) if p > 0)
```

**Explanation**

Subtracting the maximum before exponentiating prevents overflow. Filtering sets probabilities to zero and renormalises, which is equivalent to setting the logits to minus infinity. The small tolerance protects the `>=` comparison from floating-point error.

## 2. LLM cost and capacity calculator

*Coding challenge*

**Reference solution**

```python
def monthly_cost(requests, input_tokens, output_tokens, price_in, price_out,
                 cached_fraction=0.0, cached_discount=0.9, retry_rate=0.0):
    for value in (cached_fraction, cached_discount, retry_rate):
        if not 0 <= value <= 1:
            raise ValueError("fractions must be between 0 and 1")
    calls = requests * (1 + retry_rate)
    input_price = price_in * (1 - cached_fraction * cached_discount)
    return round(calls * (input_tokens * input_price + output_tokens * price_out) / 1_000_000, 2)


def kv_cache_gb(layers, kv_heads, head_dim, tokens, batch, bytes_per_value=2):
    return round(2 * layers * kv_heads * head_dim * tokens * batch * bytes_per_value / 1e9, 3)


def weights_gb(billions, bits):
    return round(billions * bits / 8, 1)
```

**Explanation**

With a long stable prompt, input dominates, so caching saves far more than shortening the output. The demo lets you see which lever matters for your own ratio. The cache formula has a factor 2 for keys and values.

## 3. Context window manager

*Coding challenge*

**Reference solution**

```python
def fit_messages(messages, budget, count):
    if not messages:
        return []
    size = lambda group: sum(count(messages[i]["content"]) for i in group)
    system = [i for i, m in enumerate(messages) if m["role"] == "system"]
    units = []
    for i, message in enumerate(messages):
        if message["role"] == "system":
            continue
        if message["role"] == "tool" and units:
            units[-1].append(i)
        else:
            units.append([i])
    kept = set(system)
    used = size(system)
    if units:
        last = units.pop()
        kept.update(last)
        used += size(last)
    if used > budget:
        raise ValueError(f"mandatory messages need {used} tokens, budget is {budget}")
    for unit in reversed(units):
        cost = size(unit)
        if used + cost > budget:
            break
        kept.update(unit)
        used += cost
    return [messages[i] for i in sorted(kept)]
```

**Explanation**

The function treats an assistant call and its tool results as one unit, because most APIs reject orphaned tool results. Stopping at the first unit that does not fit keeps the history contiguous; skipping a large old message and keeping older ones would create confusing references. In production you would replace dropped units with a summary.

## 4. Greedy decoding from a toy model

*Output prediction*

**Output**

```text
{'cat': 3, 'mat': 1, 'fish': 1, 'dog': 1}
the cat sat on the cat sat on
dog sat on the cat sat on the cat sat on the
0.5
```

**Explanation**

After "the", "cat" is the most frequent word (3 of 6). Greedy decoding then follows "cat" → "sat" (ties are resolved by first occurrence) → "on" → "the" → "cat", so it falls into a loop. Real models show the same repetition under greedy decoding, which is one reason for sampling and repetition controls. A stop condition and a maximum length are always needed.

## 5. The budget alert that never fired

*Debugging exercise*

**Reference solution**

```python
class CostGuard:
    def __init__(self, budget, price_in, price_out):
        self.budget, self.price_in, self.price_out = budget, price_in, price_out
        self.spent = 0.0

    def allow(self, estimated_cost=0.0):
        return self.spent + estimated_cost < self.budget

    def record(self, usage):
        output = usage["output"] + usage.get("reasoning", 0)
        cost = (usage["input"] * self.price_in + output * self.price_out) / 1_000_000
        self.spent += cost
        return cost


if __name__ == "__main__":
    guard = CostGuard(50.0, price_in=1.0, price_out=5.0)
    calls = 0
    while guard.allow() and calls < 100_000:
        guard.record({"input": 2000, "output": 800, "reasoning": 1200})
        calls += 1
    print(calls, "calls,", round(guard.spent, 2), "spent")
```

**Output of the corrected program**

```text
4167 calls, 50.0 spent
```

**Explanation**

1. `self.spent = cost` overwrites the total instead of adding. 2. Output tokens are billed at the input price. 3. Reasoning tokens are ignored, although they are billed as output. The guard also checks only past spending; passing an estimate for the next call prevents overshoot from one huge request. In a real system the counter must be shared between instances.

## 6. Measure randomness

*Implementation task*

**Model answer**

Expected pattern: at temperature 0 there are few distinct outputs, but not necessarily one. Extraction stays valid at low settings and degrades at 1.2 unless the output is schema-constrained. Creative output becomes more varied and, at the highest setting, less coherent. Latency follows output length rather than temperature. Record model version, date, parameters and prompts so that the test can be repeated after an upgrade. A good recommendation names the setting and the check that protects the product if the model deviates.

**Explanation**

This is your first evaluation of a probabilistic system: you describe behaviour with rates instead of a single example.

## 7. Model migration under pressure

*Scenario*

**Model answer**

Week 1: extend the evaluation set from 35 to at least 200 cases from anonymised logs, covering each customer, document type and known incidents; define pass rules, including date format and refusal rate. Run both models and list regressions by type. Weeks 2–3: adapt. Move date formatting into code instead of the prompt, adjust instructions that cause refusals, and keep one prompt version per model. Compare at least one alternative vendor, so that you are not choosing between one option and an outage. Weeks 4–5: shadow the new model on live traffic, compare automatically and by sampled human review, and then release to 5%, 25% and 100% behind a flag, enterprise customers last and informed in advance. Keep the old model as a fallback until its shutdown date, and state clearly that rollback ends then. Afterwards: monitor quality continuously, record a model owner and review date, and keep a tested second model.

**Explanation**

The deadline is fixed, so the evaluation set is the first deliverable. Behaviour that matters contractually, such as date formats, belongs in code.

## 8. API, managed endpoint or self-hosted?

*Design decision*

**Model answer**

Volume: 4,000 letters × about 1,500 input and 250 output tokens = 6 M input and 1 M output tokens a day, which is small. A public API is cheapest but is only possible with in-country processing, a suitable processing agreement and no retention. A managed endpoint in a cloud region inside the country meets the residency need, gives contractual controls and avoids operating GPUs; cost is moderate and quality is high. Self-hosting gives maximum control, but one GPU would be idle most of the day, two are needed for availability, and the team would have to learn drivers, serving and upgrades. Decision: managed endpoint in region through a thin internal gateway that removes identifiers where possible, logs access and allows a model change. Run as an overnight or micro-batch job, with clinicians approving each summary. Reconsider self-hosting if the region loses the service, regulation changes, or volume grows by more than ten times.

**Explanation**

The calculation shows that utilisation, not token price, rules out self-hosting here. The gateway keeps the decision reversible.
