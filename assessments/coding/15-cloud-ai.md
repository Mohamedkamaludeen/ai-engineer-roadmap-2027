# Practical tasks — Module 15: Cloud AI Engineering

Solutions and explanations: `assessments/answer-keys/coding/15-cloud-ai.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Least-privilege policy evaluator

*Coding challenge · Intermediate · Identity, secrets and networking*

Folder: `assessments/coding/exercises/15-cloud-ai/p01_least_privilege/`

**Problem**

Write `is_allowed(policies, action, resource)` for IAM-style policies. A policy is a list of statements `{"effect": "Allow" | "Deny", "actions": [...], "resources": [...]}`. Patterns may contain `*` (any characters). Rules: a matching Deny always wins; otherwise at least one matching Allow is needed; the default is denied. Then write `findings(policies)` that returns a sorted list of warnings for Allow statements: `"wildcard action"` if an action is `*` or ends with `:*`, and `"wildcard resource"` if a resource is exactly `*`. Return each distinct warning once, as `"<policy name>: <warning>"`.

**Input**

A dictionary from policy name to list of statements, and two strings.

**Constraints**

- Matching is case-sensitive and covers the whole string
- Special characters in patterns other than `*` are literal

**Starter code**

```python
def is_allowed(policies, action, resource):
    raise NotImplementedError


def findings(policies):
    raise NotImplementedError
```

**Demo program**

```python
policies = {
    "rag-api": [
        {"effect": "Allow", "actions": ["bedrock:InvokeModel"], "resources": ["foundation-model/embed-*", "foundation-model/chat-small"]},
        {"effect": "Allow", "actions": ["s3:*"], "resources": ["*"]},
    ]
}
for action, resource in [("bedrock:InvokeModel", "foundation-model/chat-small"), ("bedrock:InvokeModel", "foundation-model/chat-large"), ("s3:DeleteBucket", "customer-data")]:
    print(f"{action:22} {resource:30} {'allowed' if is_allowed(policies, action, resource) else 'denied'}")
print(findings(policies))
```

**Expected output of the demo**

```text
bedrock:InvokeModel    foundation-model/chat-small    allowed
bedrock:InvokeModel    foundation-model/chat-large    denied
s3:DeleteBucket        customer-data                  allowed
['rag-api: wildcard action', 'rag-api: wildcard resource']
```

**Edge cases**

- No policy at all
- Deny in another policy
- Dots and slashes in patterns

**Validation criteria**

- [ ] All tests pass
- [ ] You can rewrite the second demo statement with minimal rights

## 2. Cloud cost estimator with break-even

*Coding challenge · Intermediate · Operations*

Folder: `assessments/coding/exercises/15-cloud-ai/p02_cloud_cost_estimator/`

**Problem**

Write `token_cost(requests, input_tokens, output_tokens, price_in, price_out)` (prices per million), `provisioned_cost(units, hourly_price, hours=730)`, `units_needed(hourly_requests, tokens_per_request, unit_tokens_per_minute)` where `hourly_requests` is a list of requests per hour of a typical day, and `recommend(...)`. The number of units must cover the busiest hour. `recommend(hourly_requests, input_tokens, output_tokens, price_in, price_out, unit_tokens_per_minute, hourly_price)` returns `{"on_demand", "provisioned", "units", "utilisation", "choice"}` for a 30-day month, with money rounded to 2 decimals and utilisation (average tokens used / capacity over the day) to 3 decimals. `choice` is the cheaper option, or `"on_demand"` on a tie.

**Input**

Lists and numbers.

**Constraints**

- A month has 30 days for requests and 730 hours for provisioned capacity
- At least one unit

**Starter code**

```python
import math


def token_cost(requests, input_tokens, output_tokens, price_in, price_out):
    raise NotImplementedError


def provisioned_cost(units, hourly_price, hours=730):
    raise NotImplementedError


def units_needed(hourly_requests, tokens_per_request, unit_tokens_per_minute):
    raise NotImplementedError


def recommend(hourly_requests, input_tokens, output_tokens, price_in, price_out, unit_tokens_per_minute, hourly_price):
    raise NotImplementedError
```

**Demo program**

```python
office = [0] * 8 + [600, 1200, 1500, 1400, 900, 1300, 1400, 1100, 700] + [100] * 7
always = [sum(office) / 24] * 24
for name, profile in [("office hours", office), ("evenly spread", always)]:
    print(f"{name:14}", recommend(profile, 3000, 300, 2.0, 8.0, 60_000, 3.0))
```

**Expected output of the demo**

```text
office hours   {'on_demand': 2721.6, 'provisioned': 4380.0, 'units': 2, 'utilisation': 0.206, 'choice': 'on_demand'}
evenly spread  {'on_demand': 2721.6, 'provisioned': 2190.0, 'units': 1, 'utilisation': 0.412, 'choice': 'provisioned'}
```

**Edge cases**

- One extreme peak hour
- Hours without requests

**Validation criteria**

- [ ] All tests pass
- [ ] You can name two non-financial reasons for provisioned capacity

## 3. Readiness review of an architecture description

*Coding challenge · Intermediate · Cloud AI architecture*

Folder: `assessments/coding/exercises/15-cloud-ai/p03_readiness_review/`

**Problem**

Write `review(system)` that checks a dictionary describing a deployment and returns a list of `(severity, component, message)` sorted by severity (`"high"`, `"medium"`, `"low"`) and then by component. `system["components"]` maps names to dictionaries with `type` (`"api"`, `"database"`, `"storage"`, `"model"`, `"worker"`), and optional keys `public` (bool), `auth` (bool), `encrypted` (bool), `backup` (bool), `replicas` (int), `identity` (`"managed"` or `"key"`), `max_tokens` (int), `alerts` (bool). Rules: public without auth → high "public without authentication"; database or storage that is public → high "data store is public"; database or storage without `encrypted` → high "not encrypted"; database without backup → medium "no backup"; api with fewer than 2 replicas → medium "single replica"; identity `"key"` → medium "uses a long-lived key"; model without max_tokens → medium "no token limit"; no alerts → low "no alerts".

**Input**

One dictionary.

**Constraints**

- Missing boolean keys count as False, missing `replicas` as 1
- A component can have several findings; keep rule order for equal severity and component

**Starter code**

```python
def review(system):
    raise NotImplementedError
```

**Demo program**

```python
system = {"components": {
    "chat-api": {"type": "api", "public": True, "auth": True, "replicas": 1, "identity": "managed", "alerts": True},
    "vectors": {"type": "database", "encrypted": True, "alerts": True},
    "documents": {"type": "storage", "encrypted": True, "public": True, "auth": False, "alerts": True},
    "llm": {"type": "model", "identity": "key", "max_tokens": 800, "alerts": True},
}}
for severity, component, message in review(system):
    print(f"{severity:7} {component:10} {message}")
```

**Expected output of the demo**

```text
high    documents  public without authentication
high    documents  data store is public
medium  chat-api   single replica
medium  llm        uses a long-lived key
medium  vectors    no backup
```

**Edge cases**

- Missing keys
- Several findings in one component

**Validation criteria**

- [ ] All tests pass
- [ ] You can add a rule for data residency

## 4. Waiting costs money

*Output prediction · Intermediate · Compute*

Folder: `assessments/coding/exercises/15-cloud-ai/p04_waiting_costs_money/`

**Problem**

Estimate which platform is cheaper for an API that waits for a model and by what factor.

**Program**

```python
import math

requests = 5_000_000
duration = 20.0

function_gb, price_gb_second = 0.5, 0.0000166667
functions = requests * duration * function_gb * price_gb_second

concurrency = 80
peak_per_second = 6
containers = max(2, math.ceil(peak_per_second * duration / concurrency))
vcpu_hour, gb_hour = 0.04, 0.0045
always_on = containers * 730 * (1 * vcpu_hour + 2 * gb_hour)

print("function GB-seconds:", f"{requests * duration * function_gb:,.0f}")
print("functions:", round(functions, 2))
print("containers:", containers, "cost:", round(always_on, 2))
print("per 1,000 requests:", round(functions / 5000, 4), "vs", round(always_on / 5000, 4))
print("break-even requests:", round(always_on / (duration * function_gb * price_gb_second)))
```

**Validation criteria**

- [ ] You recognised that waiting time dominates
- [ ] You can repeat the calculation with your provider's prices

## 5. The ingestion worker that loses files

*Debugging exercise · Intermediate · Data services*

Folder: `assessments/coding/exercises/15-cloud-ai/p05_the_ingestion_worker/`

**Problem**

Storage events arrive at least once and sometimes out of order. This worker loses updates, processes duplicates and hides failures. Fix it.

**Program**

```python
class Worker:
    def __init__(self, index):
        self.index = index
        self.seen = []

    def handle(self, events):
        for event in events:
            try:
                if event["key"] in self.seen:
                    continue
                self.seen.append(event["key"])
                self.index[event["key"]] = event["body"].lower()
            except Exception:
                pass
        return "ok"
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain the role of the dead-letter queue and who looks at it

## 6. Terraform for a small RAG environment

*Implementation task · Advanced · Delivery*

**Problem**

Describe in Terraform, for one cloud: object storage for documents, a queue with dead-letter queue, a PostgreSQL database, a container service, a workload identity with minimal rights, secrets, a budget alert and one quota alert. Use two environments.

**Expected result**

`terraform plan` is clean in both environments, the application reaches its dependencies without stored keys, no data store is public, and the environment can be destroyed and recreated with one documented command each.

**Validation criteria**

- [ ] Two environments from the same modules
- [ ] Minimal identity policy
- [ ] Deletion protection for data
- [ ] Remaining manual steps documented

## 7. The 38,000 surprise

*Scenario · Advanced · Operations*

**Problem**

An AI pilot was planned at 9,000 per month and cost 38,000. Billing shows: model tokens 14,000 (planned 5,000), GPU endpoint 11,000 (planned 0), log ingestion 6,200, vector search 4,800, rest 2,000. Facts: an evaluation job runs hourly with a large model; a test endpoint from a workshop is still running; full prompts are logged; the search service has three replicas in the development environment. Analyse and fix.

**Expected result**

Measures by effect and speed with estimated savings, plus controls that prevent a repetition.

**Validation criteria**

- [ ] Ordered by savings per effort
- [ ] Owner confirmed before deletion
- [ ] Each cost item has a structural control
- [ ] Estimates add up plausibly

## 8. One architecture, three clouds, one outage plan

*Design decision · Advanced · Security and resilience*

**Problem**

Design a document assistant for 2,000 employees: 60,000 documents, permissions from the company directory, 8,000 questions a day, data in the EU, recovery within 4 hours with at most 1 hour of data loss. Give the architecture by role, the mapping to three clouds, the recovery plan and the portable interface points.

**Expected result**

A component diagram by role, a mapping table, a recovery plan with times, and a list of what would have to change when moving clouds.

**Validation criteria**

- [ ] Recovery objectives met with named mechanisms
- [ ] Model quota in the second region considered
- [ ] Permissions in the retrieval path
- [ ] Honest portability estimate
