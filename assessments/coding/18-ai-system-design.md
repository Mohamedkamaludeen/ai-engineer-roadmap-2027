# Practical tasks — Module 18: AI System Design and Architecture

Solutions and explanations: `assessments/answer-keys/coding/18-ai-system-design.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Estimation toolkit

*Coding challenge · Intermediate · Estimation*

Folder: `assessments/coding/exercises/18-ai-system-design/p01_estimation_toolkit/`

**Problem**

Write `estimate(spec)` for an LLM feature. `spec` has `daily_users`, `uses_per_user`, `input_tokens`, `output_tokens`, `price_in`, `price_out` (per million), `duration_s`, `peak_factor`, `cached_share` (share of input tokens billed at 10% of the price). Return a dictionary with `requests_day`, `avg_rps`, `peak_rps`, `peak_concurrency`, `monthly_cost` (30 days), `cost_per_request`. Write `sensitivity(spec, change=0.2)`, which increases each of `daily_users`, `uses_per_user`, `input_tokens`, `output_tokens` by the given share, one at a time, and returns a list of `(name, increase of monthly cost in percent)`, sorted by effect from high to low, then by name.

**Input**

A dictionary of numbers.

**Constraints**

- Round rps and concurrency to 2 decimals, monthly cost to 0 decimals (int), cost per request to 5 decimals, percent to 1 decimal
- Calculate percentages from unrounded costs

**Starter code**

```python
def estimate(spec):
    raise NotImplementedError


def sensitivity(spec, change=0.2):
    raise NotImplementedError
```

**Demo program**

```python
spec = dict(daily_users=12_000, uses_per_user=5, input_tokens=6000, output_tokens=350, price_in=0.5, price_out=2.0,
            duration_s=6, peak_factor=4, cached_share=0.0)
for key, value in estimate(spec).items():
    print(f"{key:17} {value}")
print("with 70% cached input:", estimate({**spec, "cached_share": 0.7})["monthly_cost"])
print("most sensitive:", sensitivity(spec)[:3])
```

**Expected output of the demo**

```text
requests_day      60000
avg_rps           0.69
peak_rps          2.78
peak_concurrency  16.67
monthly_cost      6660
cost_per_request  0.0037
with 70% cached input: 3258
most sensitive: [('daily_users', 20.0), ('uses_per_user', 20.0), ('input_tokens', 16.2)]
```

**Edge cases**

- Full caching
- Very short outputs

**Validation criteria**

- [ ] All tests pass
- [ ] You can do the worked example without a computer within 10%

## 2. Fair rate limiting for tenants

*Coding challenge · Advanced · Quality attributes*

Folder: `assessments/coding/exercises/18-ai-system-design/p02_fair_rate_limiting/`

**Problem**

Write a class `TokenBudget(clock)` for token-based limits. `configure(tenant, per_minute, burst)` defines a bucket that refills continuously with `per_minute / 60` tokens per second up to `burst` and starts full. `reserve(tenant, estimate)` returns `(True, reservation_id)` if enough tokens are available, otherwise `(False, seconds_to_wait)` rounded up to whole seconds. A request larger than `burst` raises `ValueError`. `settle(reservation_id, actual)` corrects the bucket: unused tokens are returned (not above `burst`), and extra use is deducted, possibly below zero. Unknown tenants raise `KeyError`.

**Input**

Numbers, tenant names and a clock function in seconds.

**Constraints**

- A reservation can be settled only once (`KeyError` otherwise)
- Tenants never influence one another

**Starter code**

```python
import math


class TokenBudget:
    def __init__(self, clock):
        raise NotImplementedError

    def configure(self, tenant, per_minute, burst):
        raise NotImplementedError

    def reserve(self, tenant, estimate):
        raise NotImplementedError

    def settle(self, reservation_id, actual):
        raise NotImplementedError
```

**Demo program**

```python
now = [0.0]
budget = TokenBudget(lambda: now[0])
budget.configure("startup", per_minute=6_000, burst=4_000)
budget.configure("bank", per_minute=60_000, burst=20_000)
ok, first = budget.reserve("startup", 3_500)
print("startup 3500:", ok)
print("startup 3500 again:", budget.reserve("startup", 3_500))
print("bank is unaffected:", budget.reserve("bank", 15_000)[0])
budget.settle(first, 1_200)
print("after settling with 1200 real tokens:", budget.reserve("startup", 2_500)[0])
```

**Expected output of the demo**

```text
startup 3500: True
startup 3500 again: (False, 30)
bank is unaffected: True
after settling with 1200 real tokens: True
```

**Edge cases**

- Actual use above the estimate
- Request larger than the burst
- Long idle time

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain what changes with three gateway instances

## 3. Architecture as data: find single points of failure

*Coding challenge · Advanced · Core architectures*

Folder: `assessments/coding/exercises/18-ai-system-design/p03_architecture_as_data/`

**Problem**

Write `analyse(components, flows)`. `components` maps a name to `{"availability": float, "replicas": int}`; with n replicas, a component is available with `1 − (1 − a)ⁿ`. `flows` maps a user journey to a list of steps. A step is a component name (required), a tuple `("any", [names])` (one of them must work) or a tuple `("optional", name)` (its failure does not stop the journey). Return per flow `availability` (rounded to 6 decimals) and `single_points` (sorted list of required components with one replica). Also return, under the key `"_shared"`, the sorted list of single points that occur in all flows.

**Input**

Two dictionaries.

**Constraints**

- Components in `"any"` are independent of one another
- An `"any"` group with one name counts as required

**Starter code**

```python
def analyse(components, flows):
    raise NotImplementedError
```

**Demo program**

```python
components = {
    "gateway": {"availability": 0.995, "replicas": 3}, "database": {"availability": 0.999, "replicas": 1},
    "search": {"availability": 0.995, "replicas": 2}, "reranker": {"availability": 0.98, "replicas": 1},
    "primary model": {"availability": 0.995, "replicas": 1}, "backup model": {"availability": 0.99, "replicas": 1},
}
before = {"ask": ["gateway", "database", "search", "reranker", "primary model"]}
after = {"ask": ["gateway", "database", "search", ("optional", "reranker"), ("any", ["primary model", "backup model"])]}
for name, flows in (("before", before), ("after", after)):
    result = analyse(components, flows)["ask"]
    hours = (1 - result["availability"]) * 730
    print(f"{name:7} {result['availability']:.4%}  about {hours:.1f} h down per month  single points: {result['single_points']}")
```

**Expected output of the demo**

```text
before  97.4100%  about 18.9 h down per month  single points: ['database', 'primary model', 'reranker']
after   99.8925%  about 0.8 h down per month  single points: ['database']
```

**Edge cases**

- Group with one member
- Optional components
- Several journeys

**Validation criteria**

- [ ] All tests pass
- [ ] You can name two dependencies that break the independence assumption

## 4. Where does the time go?

*Output prediction · Intermediate · Estimation*

Folder: `assessments/coding/exercises/18-ai-system-design/p04_where_does_the_time/`

**Problem**

Predict which change reduces the time to the first token most.

**Program**

```python
def ttft(rewrite, embed, search, rerank, prompt_tokens, cached=0, prefill_per_second=10_000, parallel=False):
    retrieval = max(embed + search, 0.12) if parallel else embed + search + 0.12
    return round(rewrite + retrieval + rerank + (prompt_tokens - cached) / prefill_per_second, 2)


base = dict(rewrite=0.6, embed=0.05, search=0.08, rerank=0.45, prompt_tokens=14_000)
print("baseline:                  ", ttft(**base))
print("parallel keyword + vector: ", ttft(**base, parallel=True))
print("skip rewrite on first turn:", ttft(**{**base, "rewrite": 0.0}))
print("half the passages:         ", ttft(**{**base, "prompt_tokens": 7_500, "rerank": 0.45}))
print("cache 6,000 prefix tokens: ", ttft(**base, cached=6_000))
print("all together:              ", ttft(**{**base, "rewrite": 0.0, "prompt_tokens": 7_500}, cached=6_000, parallel=True))
```

**Validation criteria**

- [ ] You identified prompt processing as the largest part
- [ ] You can build the same table for a system of your own

## 5. The review that missed the leak

*Debugging exercise · Advanced · Quality attributes*

Folder: `assessments/coding/exercises/18-ai-system-design/p05_the_review/`

**Problem**

This function builds the cache key and retrieval filter for a multi-tenant assistant. A security test shows that one tenant can receive another's data and that revoked users keep access. Find the problems.

**Program**

```python
def build_request(body, session):
    tenant = body.get("tenant_id") or session["tenant"]
    return {
        "cache_key": body["question"].strip().lower(),
        "filter": {"tenant": tenant, "groups": session.get("groups_at_login", ["*"])},
        "model": body.get("model", "default"),
    }
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can add these points to your design review checklist

## 6. Design document with review

*Implementation task · Intermediate · Evaluation and operations by design*

**Problem**

Write a design document of at most four pages for one scenario in this module. Ask one person for a review with the checklist: requirements, estimates, data flow, trust boundaries, failure table, evaluation, release plan, cost, open questions.

**Expected result**

A document with one overview diagram, one sequence for the main path, numbers with assumptions, at least three decisions with alternatives, and the changes made after the review.

**Validation criteria**

- [ ] Numbers with assumptions
- [ ] Three decisions with alternatives
- [ ] Failure table complete
- [ ] Review comments answered

## 7. Timed design: insurance claims

*Scenario · Advanced · Interview scenarios*

**Problem**

45 minutes: An insurer receives 6,000 claims a day with photos, PDFs and free text. Today 300 people decide on them. Goal: decide simple claims within minutes, detect fraud signals, and support people with difficult ones. Wrong rejections are legally critical. Design the system and present it.

**Expected result**

A complete answer in the structure of the module with estimates, separated responsibilities of models and rules, human control, evaluation and phased release.

**Validation criteria**

- [ ] Asked or stated key assumptions
- [ ] Estimates before design
- [ ] No automatic rejection
- [ ] Shadow phase and gates
- [ ] Score of at least 21 of 28

## 8. Internal AI platform for 60 teams

*Design decision · Advanced · Interview scenarios*

**Problem**

A company with 60 product teams wants to avoid 60 different solutions for model access, RAG, evaluation and monitoring. Design the platform: what is shared, what stays with the teams, how it starts, and how you measure success.

**Expected result**

Scope with non-goals, components, responsibilities, adoption path, governance and success metrics.

**Validation criteria**

- [ ] Clear shared and team-owned parts
- [ ] Starts small with pilot teams
- [ ] Non-goals named
- [ ] Success metrics beyond number of users
