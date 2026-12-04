# Solutions — Module 15: Cloud AI Engineering

## 1. Least-privilege policy evaluator

*Coding challenge*

**Reference solution**

```python
import re


def _match(patterns, value):
    return any(re.fullmatch(".*".join(map(re.escape, p.split("*"))), value, re.DOTALL) for p in patterns)


def is_allowed(policies, action, resource):
    allowed = False
    for statements in policies.values():
        for s in statements:
            if _match(s["actions"], action) and _match(s["resources"], resource):
                if s["effect"] == "Deny":
                    return False
                allowed = True
    return allowed


def findings(policies):
    result = set()
    for name, statements in policies.items():
        for s in statements:
            if s["effect"] != "Allow":
                continue
            if any(a == "*" or a.endswith(":*") for a in s["actions"]):
                result.add(f"{name}: wildcard action")
            if "*" in s["resources"]:
                result.add(f"{name}: wildcard resource")
    return sorted(result)
```

**Explanation**

Default deny plus explicit deny is the model of all large clouds, although the details differ. The demo shows how one convenient `s3:*` statement allows deleting customer data, which is the kind of permission a manipulated tool would use.

## 2. Cloud cost estimator with break-even

*Coding challenge*

**Reference solution**

```python
import math


def token_cost(requests, input_tokens, output_tokens, price_in, price_out):
    return requests * (input_tokens * price_in + output_tokens * price_out) / 1_000_000


def provisioned_cost(units, hourly_price, hours=730):
    return units * hourly_price * hours


def units_needed(hourly_requests, tokens_per_request, unit_tokens_per_minute):
    peak = max(hourly_requests) * tokens_per_request / 60
    return max(1, math.ceil(peak / unit_tokens_per_minute))


def recommend(hourly_requests, input_tokens, output_tokens, price_in, price_out, unit_tokens_per_minute, hourly_price):
    tokens = input_tokens + output_tokens
    units = units_needed(hourly_requests, tokens, unit_tokens_per_minute)
    on_demand = token_cost(30 * sum(hourly_requests), input_tokens, output_tokens, price_in, price_out)
    provisioned = provisioned_cost(units, hourly_price)
    capacity = units * unit_tokens_per_minute * 60 * len(hourly_requests)
    return {
        "on_demand": round(on_demand, 2),
        "provisioned": round(provisioned, 2),
        "units": units,
        "utilisation": round(sum(hourly_requests) * tokens / capacity, 3),
        "choice": "provisioned" if provisioned < on_demand else "on_demand",
    }
```

**Explanation**

Both demo profiles have the same number of requests. Provisioned capacity must cover the peak, so uneven traffic lowers utilisation and changes the decision. Daily averages hide this, which is why you need the hourly profile.

## 3. Readiness review of an architecture description

*Coding challenge*

**Reference solution**

```python
RULES = [
    ("high", "public without authentication", lambda c: c.get("public") and not c.get("auth")),
    ("high", "data store is public", lambda c: c["type"] in ("database", "storage") and c.get("public")),
    ("high", "not encrypted", lambda c: c["type"] in ("database", "storage") and not c.get("encrypted")),
    ("medium", "no backup", lambda c: c["type"] == "database" and not c.get("backup")),
    ("medium", "single replica", lambda c: c["type"] == "api" and c.get("replicas", 1) < 2),
    ("medium", "uses a long-lived key", lambda c: c.get("identity") == "key"),
    ("medium", "no token limit", lambda c: c["type"] == "model" and not c.get("max_tokens")),
    ("low", "no alerts", lambda c: not c.get("alerts")),
]
ORDER = {"high": 0, "medium": 1, "low": 2}


def review(system):
    found = [
        (severity, name, message)
        for name, component in system["components"].items()
        for severity, message, failed in RULES
        if failed(component)
    ]
    return sorted(found, key=lambda f: (ORDER[f[0]], f[1]))
```

**Explanation**

Rules as data make the review easy to extend and to explain. Treating missing information as unsafe is a deliberate choice: an undocumented setting should create a question. Policy tools for Terraform plans work in the same way.

## 4. Waiting costs money

*Output prediction*

**Output**

```text
function GB-seconds: 50,000,000
functions: 833.34
containers: 2 cost: 71.54
per 1,000 requests: 0.1667 vs 0.0143
break-even requests: 429239
```

**Explanation**

The prices are illustrative; use current ones for a real decision. Functions are billed for the entire waiting time of each request. Two small containers hold 160 waiting requests and cost the same at any traffic. Above the break-even number of requests, the containers are cheaper, and below it, functions are.

## 5. The ingestion worker that loses files

*Debugging exercise*

**Reference solution**

```python
class Worker:
    def __init__(self, index, max_attempts=3):
        self.index = index
        self.versions = {}
        self.attempts = {}
        self.dead = []
        self.max_attempts = max_attempts

    def handle(self, events):
        """Return the events that must be delivered again."""
        retry = []
        for event in events:
            key, version = event["key"], event["version"]
            if version <= self.versions.get(key, -1):
                continue
            try:
                if event.get("deleted"):
                    self.index.pop(key, None)
                else:
                    self.index[key] = event["body"].lower()
                self.versions[key] = version
            except Exception as exc:
                attempt = self.attempts.get((key, version), 0) + 1
                self.attempts[(key, version)] = attempt
                if attempt >= self.max_attempts:
                    self.dead.append((key, version, type(exc).__name__))
                else:
                    retry.append(event)
        return retry


if __name__ == "__main__":
    worker = Worker({})
    print(worker.handle([{"key": "a", "version": 2, "body": "NEW"}, {"key": "a", "version": 1, "body": "OLD"}]), worker.index)
    bad = [{"key": "b", "version": 1, "body": None}]
    for _ in range(3):
        bad = worker.handle(bad)
    print("to retry:", bad, "| dead letters:", worker.dead)
```

**Output of the corrected program**

```text
[] {'a': 'new'}
to retry: [] | dead letters: [('b', 1, 'AttributeError')]
```

**Explanation**

1. Tracking only the key treats an update as a duplicate; compare versions. 2. An older event that arrives late would overwrite newer data; ignore lower versions. 3. The key is marked as seen before the work succeeds, so a failure is never repeated. 4. `except: pass` hides errors; return failed events for redelivery and move them to a dead-letter list after some attempts. 5. Deletions were not handled. In a real service the versions live in the database, updated in the same transaction as the index.

## 6. Terraform for a small RAG environment

*Implementation task*

**Model answer**

Modules: `network`, `data` (storage, queue, database), `app` (registry, container service, identity) and `ops` (budget, alerts, dashboards). Keep `data` in its own state with deletion protection, because it changes rarely and holds value. Environments are folders with variable files for sizes, replicas and limits. The identity policy names one bucket prefix, one queue, one secret and one model. Database access works through private networking and a managed secret or identity login. CI runs format, validate, a security scanner and plan on pull requests, and applies with a federated identity after approval. Document the manual steps that remain, such as quota requests and model access approvals, since they are typical reasons for failed recoveries.

**Explanation**

Separating long-lived data from fast-changing services is the structural decision that protects you from the worst mistakes.

## 7. The 38,000 surprise

*Scenario*

**Model answer**

Today: delete the workshop endpoint (−11,000) after confirming the owner; reduce the development search service to the minimum size or switch it off at night (about −3,000); stop logging complete prompts and keep metadata with a 5% redacted sample (about −5,500). This week: run the evaluation on changes and once at night instead of hourly, cache unchanged cases and use the large model only where needed (most of the extra 9,000). Expected: near or below the plan. Controls: mandatory tags with owner and expiry date, automatic removal of untagged or expired resources in development accounts, budgets per environment with alerts at 50, 80 and 100%, hard limits on tokens per job, a cost estimate in each design review, and a weekly cost chart per feature. Communicate openly: the product's own usage caused less than 20% of the bill, and the rest was missing control.

**Explanation**

The largest items were idle or diagnostic resources and not customer use. Expiry dates and ownership prevent this class of problem better than manual vigilance.

## 8. One architecture, three clouds, one outage plan

*Design decision*

**Model answer**

Roles: identity provider, web and API containers (two zones), ingestion queue and workers, object storage with versioning, PostgreSQL with vectors and permissions, managed model in an EU region, secrets, observability. Mapping: AWS: ECS, SQS, S3, RDS, Bedrock, Secrets Manager. Azure: Container Apps, Service Bus, Blob, PostgreSQL Flexible Server, AI Foundry, Key Vault. Google: Cloud Run, Pub/Sub, Cloud Storage, Cloud SQL, Vertex AI, Secret Manager. Recovery: database with point-in-time restore and a replica in a second EU region (data loss in minutes); storage replicated; images and Terraform are available in both regions; quota for the model requested in the second region and the fallback model evaluated; a restore exercise every six months with a target of 2 hours, which leaves reserve. The index is part of the database backup, so no re-embedding is needed. Portable points: OCI images, SQL schema, model interface, prompts and evaluation set, OpenTelemetry. To be changed: identity, events, networking, Terraform providers and alert rules, estimated at 4 to 6 weeks.

**Explanation**

Keeping vectors in the relational database simplifies both permissions and recovery at this scale. The evaluation set is what makes a change of model or cloud verifiable.
