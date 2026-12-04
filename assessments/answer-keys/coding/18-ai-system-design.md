# Solutions — Module 18: AI System Design and Architecture

## 1. Estimation toolkit

*Coding challenge*

**Reference solution**

```python
def _request_cost(s):
    effective_input = s["input_tokens"] * (1 - 0.9 * s["cached_share"])
    return (effective_input * s["price_in"] + s["output_tokens"] * s["price_out"]) / 1_000_000


def _monthly(s):
    return s["daily_users"] * s["uses_per_user"] * 30 * _request_cost(s)


def estimate(spec):
    requests = spec["daily_users"] * spec["uses_per_user"]
    average = requests / 86_400
    peak = average * spec["peak_factor"]
    return {
        "requests_day": requests,
        "avg_rps": round(average, 2),
        "peak_rps": round(peak, 2),
        "peak_concurrency": round(peak * spec["duration_s"], 2),
        "monthly_cost": round(_monthly(spec)),
        "cost_per_request": round(_request_cost(spec), 5),
    }


def sensitivity(spec, change=0.2):
    base = _monthly(spec)
    effects = []
    for name in ("daily_users", "uses_per_user", "input_tokens", "output_tokens"):
        changed = _monthly({**spec, name: spec[name] * (1 + change)})
        effects.append((name, round(100 * (changed / base - 1), 1)))
    return sorted(effects, key=lambda e: (-e[1], e[0]))
```

**Explanation**

The structure is always volume × tokens × price, plus rate × duration for concurrency. The sensitivity list shows which assumption deserves measurement. For long prompts this is the input length, and after caching it can be the output.

## 2. Fair rate limiting for tenants

*Coding challenge*

**Reference solution**

```python
import itertools
import math


class TokenBudget:
    def __init__(self, clock):
        self.clock, self.buckets, self.open, self.ids = clock, {}, {}, itertools.count(1)

    def configure(self, tenant, per_minute, burst):
        self.buckets[tenant] = {"rate": per_minute / 60, "burst": burst, "level": burst, "at": self.clock()}

    def _refresh(self, bucket):
        now = self.clock()
        bucket["level"] = min(bucket["burst"], bucket["level"] + (now - bucket["at"]) * bucket["rate"])
        bucket["at"] = now
        return bucket

    def reserve(self, tenant, estimate):
        bucket = self._refresh(self.buckets[tenant])
        if estimate > bucket["burst"]:
            raise ValueError("request can never fit into the burst size")
        if bucket["level"] < estimate:
            return False, math.ceil((estimate - bucket["level"]) / bucket["rate"])
        bucket["level"] -= estimate
        reservation = next(self.ids)
        self.open[reservation] = (tenant, estimate)
        return True, reservation

    def settle(self, reservation_id, actual):
        tenant, estimate = self.open.pop(reservation_id)
        bucket = self._refresh(self.buckets[tenant])
        bucket["level"] = min(bucket["burst"], bucket["level"] + estimate - actual)
```

**Explanation**

Requests have very different sizes, so limiting requests per minute is unfair; tokens are the right unit. The output length is unknown in advance, so you reserve an estimate and settle later. With several gateway instances, the bucket belongs in a shared store with an atomic operation.

## 3. Architecture as data: find single points of failure

*Coding challenge*

**Reference solution**

```python
def analyse(components, flows):
    def works(name):
        c = components[name]
        return 1 - (1 - c["availability"]) ** c["replicas"]

    report = {}
    for flow, steps in flows.items():
        total, single = 1.0, set()
        for step in steps:
            kind, target = step if isinstance(step, tuple) else ("any", [step])
            if kind == "optional":
                continue
            failure = 1.0
            for name in target:
                failure *= 1 - works(name)
            total *= 1 - failure
            if len(target) == 1 and components[target[0]]["replicas"] == 1:
                single.add(target[0])
        report[flow] = {"availability": round(total, 6), "single_points": sorted(single)}
    shared = set.intersection(*(set(r["single_points"]) for r in report.values())) if report else set()
    return {**report, "_shared": sorted(shared)}
```

**Explanation**

Two design decisions without new hardware, an optional reranker and a tested second model, reduce the calculated downtime from about 19 hours to less than one. The calculation assumes independent failures. Models in the same region or account can fail together, so reality is worse than the formula.

## 4. Where does the time go?

*Output prediction*

**Output**

```text
baseline:                   2.7
parallel keyword + vector:  2.58
skip rewrite on first turn: 2.1
half the passages:          2.05
cache 6,000 prefix tokens:  2.1
all together:               0.73
```

**Explanation**

Prompt processing takes 1.4 of 2.7 seconds, so fewer passages and prefix caching help most, followed by removing the rewriting step when it is not needed. Parallel search is elegant and saves only about 0.1 s. Measure first, then optimise in the order of the numbers.

## 5. The review that missed the leak

*Debugging exercise*

**Reference solution**

```python
import hashlib
import json

ALLOWED_MODELS = {"default", "fast"}


def build_request(body, session, current_groups):
    """current_groups(user) asks the directory now, with a short cache."""
    tenant, user = session["tenant"], session["user"]
    groups = sorted(current_groups(user))
    model = body.get("model", "default")
    if model not in ALLOWED_MODELS:
        raise ValueError("model not allowed")
    scope = json.dumps([tenant, groups, model, body["question"].strip().lower()])
    return {
        "cache_key": hashlib.sha256(scope.encode()).hexdigest(),
        "filter": {"tenant": tenant, "groups": groups},
        "model": model,
    }


if __name__ == "__main__":
    directory = {"ana": ["hr", "all"], "bob": ["all"]}
    ana = build_request({"question": "Salary bands?", "tenant_id": "other"}, {"tenant": "t1", "user": "ana"}, directory.get)
    bob = build_request({"question": "Salary bands?"}, {"tenant": "t1", "user": "bob"}, directory.get)
    print(ana["filter"], bob["filter"], "| same cache entry:", ana["cache_key"] == bob["cache_key"])
```

**Output of the corrected program**

```text
{'tenant': 't1', 'groups': ['all', 'hr']} {'tenant': 't1', 'groups': ['all']} | same cache entry: False
```

**Explanation**

1. The client can send any `tenant_id`; take it from the authenticated session. 2. The cache key contains only the question, so answers cross tenants and permission levels. 3. Groups are frozen at login, so a revoked right remains until logout. 4. The default `["*"]` gives access to everything if information is missing; the safe default is nothing. 5. The client may choose any model, which is a cost risk.

## 6. Design document with review

*Implementation task*

**Model answer**

Structure: 1. Problem, users, non-goals. 2. Requirements with numbers. 3. Estimates with the most sensitive assumption. 4. Overview with trust boundaries. 5. Main path and data model. 6. Decisions with alternatives and the condition for changing them. 7. Failure table. 8. Evaluation and release with gates. 9. Security and privacy. 10. Cost and operation. 11. Open questions with owners. Typical review findings are missing permission revocation, no defined behaviour during model outages, unrealistic token assumptions, and evaluation without an owner. Record how you reacted to each comment, including those that you rejected with reasons.

**Explanation**

The document is also portfolio material: it shows how you think, which code alone cannot.

## 7. Timed design: insurance claims

*Scenario*

**Model answer**

Questions: share of simple claims, limits per claim, legal duty for explanations, existing core system, languages. Assumptions: 35% simple; 5 documents per claim. Estimate: 6,000 × about 12,000 tokens = 72 M input tokens a day, which is affordable; images dominate. Design: intake with queue → classification and extraction with evidence → validation against the policy in the core system → rules decide on coverage and amount → automatic payment only for simple, clearly covered, low amounts → everything else goes to people with a prepared file. Rejections are always decided by people. Fraud: gradient boosting on structured features, image duplicate search and text signals create a score for review, never an automatic rejection. Security: instructions inside uploaded documents are treated as data, and the reader has no tools. Evaluation: 500 historical claims with audited decisions; metrics are field accuracy, wrong payments, missed coverage, and agreement with experts, by type and customer group. Release: shadow for four weeks, then suggestions for staff, then automatic payment up to 200, then higher limits with data. Monitoring: overrides by staff, complaints, drift in claim types, cost per claim. Risks: automation bias, unfair treatment, changed fraud patterns.
Score yourself 0–4 each: clarification, estimates, architecture, deep dive, failure and security, evaluation, communication. 21 of 28 is a good result.

**Explanation**

The central decision is which actions a model may trigger. Payment of small clear claims is reversible and limited; rejection is not and stays with people.

## 8. Internal AI platform for 60 teams

*Design decision*

**Model answer**

Principle: shared where mistakes are expensive or work is identical, and free where product knowledge matters. Phase 1 (8 weeks, 3 pilot teams): model gateway with identity, quotas, approved models, logging with redaction and cost per team, and a client library. Phase 2: evaluation service with dataset storage, runner and CI integration, because it raises quality most. Phase 3: ingestion and retrieval as a service with permission connectors for common sources. Non-goals: a visual agent builder, one prompt for all, and forced use. Teams own prompts, evaluation sets, product decisions and on-call for their feature; the platform owns availability, security basics and upgrades. Governance: data classes are technically linked with models; high-risk uses go through review; others follow published rules. Operation: service objective for the gateway, two instances in different zones, documented emergency path. Success: time from idea to first evaluated pilot, share of AI traffic over the gateway, incidents, cost per successful task, and satisfaction of developers. Main risk: the platform becomes a bottleneck, so every component needs self-service and an exit.

**Explanation**

Starting with the gateway gives immediate control and visibility with little friction. Evaluation comes second because it helps teams decide, while a large framework would decide for them.
