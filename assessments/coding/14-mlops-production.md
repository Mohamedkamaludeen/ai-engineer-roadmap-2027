# Practical tasks — Module 14: Production AI Engineering and MLOps

Solutions and explanations: `assessments/answer-keys/coding/14-mlops-production.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Drift monitor with PSI

*Coding challenge · Intermediate · Monitoring and drift*

Folder: `assessments/coding/exercises/14-mlops-production/p01_drift_monitor/`

**Problem**

Write `bin_edges(reference, bins)` that returns `bins − 1` inner quantile edges of the reference sample, `psi(reference, current, edges)` and `monitor(reference, current, bins=10, warn=0.1, alert=0.25, min_n=100)`, which returns a dictionary per feature with `status` (`"ok"`, `"warn"`, `"alert"` or `"insufficient"`) and `psi` (rounded to 3 decimals or None). Use a minimum share of 0.0001 per bin to avoid division by zero.

**Input**

`reference` and `current` map feature names to lists of numbers.

**Constraints**

- Edge `i` is the sorted reference value at index `len × i // bins`; remove duplicate edges
- A value belongs to the bin counted by the number of edges that are less than or equal to it
- A feature missing in `current` has the status "insufficient"

**Starter code**

```python
import math
from bisect import bisect_right


def bin_edges(reference, bins=10):
    raise NotImplementedError


def psi(reference, current, edges):
    raise NotImplementedError


def monitor(reference, current, bins=10, warn=0.1, alert=0.25, min_n=100):
    raise NotImplementedError
```

**Demo program**

```python
import random
rng = random.Random(7)
reference = {"amount": [rng.lognormvariate(3, 0.5) for _ in range(4000)], "age": [rng.gauss(40, 10) for _ in range(4000)],
             "items": [rng.randint(1, 6) for _ in range(4000)]}
current = {"amount": [rng.lognormvariate(3, 0.5) * 1.15 for _ in range(2000)], "age": [rng.gauss(40, 10) for _ in range(2000)],
           "items": [rng.randint(3, 9) for _ in range(2000)]}
for feature, result in monitor(reference, current).items():
    print(f"{feature:8} {result['status']}")
```

**Expected output of the demo**

```text
amount   ok
age      ok
items    alert
```

**Edge cases**

- Constant feature in the reference
- Values outside the reference range
- Too few current values

**Validation criteria**

- [ ] All tests pass
- [ ] You can calculate the worked example by hand
- [ ] You can say what to check before retraining after an alert

## 2. Circuit breaker for a slow or failing model

*Coding challenge · Intermediate · Reliability and observability*

Folder: `assessments/coding/exercises/14-mlops-production/p02_circuit_breaker/`

**Problem**

Write `Breaker(threshold, window, cooldown, slow, clock)`. `call(func)` runs a function that returns `(result, duration)` and either returns the result or raises. A call counts as a failure if it raises or if its duration exceeds `slow`. When at least `threshold` of the last `window` calls failed (and at least `window` calls were observed), the breaker opens. While open, `call` raises `Open` without running the function until `cooldown` seconds have passed. Then one trial call is allowed (half-open): success closes the breaker and clears the history, failure opens it again. Property `state` is `"closed"`, `"open"` or `"half-open"`.

**Input**

Numbers and a clock function that returns seconds.

**Constraints**

- A slow but successful call still returns its result
- The original exception is passed on to the caller

**Starter code**

```python
class Open(Exception):
    pass


class Breaker:
    def __init__(self, threshold, window, cooldown, slow, clock):
        raise NotImplementedError

    @property
    def state(self):
        raise NotImplementedError

    def call(self, func):
        raise NotImplementedError
```

**Demo program**

```python
time_now = [0.0]
breaker = Breaker(threshold=3, window=4, cooldown=30, slow=5, clock=lambda: time_now[0])
durations = [1.2, 1.4, 12.0, 14.5, 13.0]
for d in durations:
    print(f"{d:>5}s ->", breaker.call(lambda: ("answer", d)), breaker.state)
try:
    breaker.call(lambda: ("answer", 1.0))
except Open as exc:
    print("blocked:", exc, "-> use the fallback")
time_now[0] = 31
print("after cooldown:", breaker.state, "->", breaker.call(lambda: ("answer", 1.1)), breaker.state)
```

**Expected output of the demo**

```text
  1.2s -> answer closed
  1.4s -> answer closed
 12.0s -> answer closed
 14.5s -> answer closed
 13.0s -> answer open
blocked: circuit is open -> use the fallback
after cooldown: half-open -> answer closed
```

**Edge cases**

- Success that is too slow
- Failure during the trial call
- Fewer calls than the window

**Validation criteria**

- [ ] All tests pass
- [ ] You can choose sensible values for a model with a normal p95 of 4 seconds

## 3. Capacity planner for inference

*Coding challenge · Advanced · GPU and scale*

Folder: `assessments/coding/exercises/14-mlops-production/p03_capacity_planner/`

**Problem**

Write `replicas(rate, duration, slots, target=0.7, spare=1)` using Little's law: the number of replicas so that the average concurrency uses at most `target` of the slots, plus `spare`. Write `simulate(arrivals, duration, servers, max_queue)` for a service with `servers` parallel slots and constant `duration`. `arrivals` is a sorted list of times. A request that arrives when all slots are busy waits in a first-in-first-out queue, unless `max_queue` requests are already waiting; then it is rejected. Return `{"served", "rejected", "max_wait", "p95_latency"}`, where latency is waiting plus duration, p95 is the sorted value at index `ceil(0.95 × n) − 1`, and values are rounded to 2 decimals.

**Input**

Numbers and a list of times in seconds.

**Constraints**

- A slot that becomes free at time t can serve a request that arrives at t
- With no served requests, `max_wait` and `p95_latency` are 0.0

**Starter code**

```python
import math


def replicas(rate, duration, slots, target=0.7, spare=1):
    raise NotImplementedError


def simulate(arrivals, duration, servers, max_queue):
    raise NotImplementedError
```

**Demo program**

```python
print("replicas needed:", replicas(rate=12, duration=6, slots=16))
arrivals = [i * 0.1 for i in range(600)]
for name, servers, queue in [("enough capacity", 22, 1000), ("overload, endless queue", 14, 1000), ("overload, short queue", 14, 10)]:
    print(f"{name:24}", simulate(arrivals, duration=2, servers=servers, max_queue=queue))
```

**Expected output of the demo**

```text
replicas needed: 8
enough capacity          {'served': 600, 'rejected': 0, 'max_wait': 0.0, 'p95_latency': 2.0}
overload, endless queue  {'served': 600, 'rejected': 0, 'max_wait': 25.2, 'p95_latency': 26.0}
overload, short queue    {'served': 430, 'rejected': 170, 'max_wait': 1.6, 'p95_latency': 3.6}
```

**Edge cases**

- No queue allowed
- Simultaneous arrivals
- Slot becomes free exactly at arrival

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain the three demo lines to a product manager

## 4. Sticky assignment and canary share

*Output prediction · Intermediate · Release strategies*

Folder: `assessments/coding/exercises/14-mlops-production/p04_sticky_assignment/`

**Problem**

Predict whether users change their group when the canary share grows from 10% to 30%, and what happens if the experiment name changes.

**Program**

```python
import hashlib


def bucket(user, salt):
    return int(hashlib.sha256(f"{salt}:{user}".encode()).hexdigest(), 16) % 100


def group(user, salt, share):
    return "new" if bucket(user, salt) < share else "old"


users = [f"user{i}" for i in range(10_000)]
at10 = {u for u in users if group(u, "ranker-v2", 10) == "new"}
at30 = {u for u in users if group(u, "ranker-v2", 30) == "new"}
print("close to 10%:", 900 < len(at10) < 1100)
print("early users stay in the new group:", at10 <= at30)

other = {u for u in users if group(u, "ranker-v3", 10) == "new"}
overlap = len(at10 & other) / len(at10)
print("same users hit by the next experiment, about 10%:", 0.06 < overlap < 0.14)
same_salt = {u for u in users if group(u, "ranker-v2", 10) == "new"}
print("without a new salt, the same users are always first:", same_salt == at10)
```

**Validation criteria**

- [ ] You predicted that at10 is a subset of at30
- [ ] You can implement this in a service without storing assignments

## 5. The inference service that dies under load

*Debugging exercise · Intermediate · Serving models*

Needs: fastapi, httpx

Folder: `assessments/coding/exercises/14-mlops-production/p05_the_inference/`

**Problem**

Under load this service returns other users' results, becomes unresponsive during inference and is marked ready before the model works. Fix it.

**Program**

```python
import time

from fastapi import FastAPI

app = FastAPI()
model = None
current = {}


def load():
    global model
    time.sleep(0.2)
    model = lambda text: text.upper()


@app.get("/ready")
async def ready():
    return {"status": "ok"}


@app.post("/predict")
async def predict(body: dict):
    current["text"] = body["text"]
    time.sleep(0.05)
    if model is None:
        load()
    return {"result": model(current["text"])}
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain which Kubernetes probe uses which endpoint

## 6. Train, gate, register, serve

*Implementation task · Advanced · Pipelines and automation*

**Problem**

Build a pipeline with four commands: `validate`, `train`, `evaluate` and `promote`. Use any small tabular dataset and MLflow or your own JSON registry. The service loads the model with the alias "production". `promote` may change the alias only if the candidate beats the current model by a defined margin on the same test data and passes a segment check.

**Expected result**

A run with good data promotes a better model. A run with a broken column stops at validate. A weaker candidate is registered but not promoted. A rollback command restores the previous alias within seconds.

**Validation criteria**

- [ ] All four outcomes demonstrated
- [ ] Manifest complete enough to repeat the run
- [ ] Swap without downtime
- [ ] Rollback tested

## 7. Revenue falls, all metrics are green

*Scenario · Advanced · Monitoring and drift*

**Problem**

A recommendation model was released three weeks ago. Latency, errors and offline AUC are good. Click rate is +4%, but revenue per session is −6%. Drift monitors show no alerts. The old model is still available. What do you do?

**Expected result**

Immediate limitation of damage, hypotheses with checks, and corrections to the release process.

**Validation criteria**

- [ ] Quick limitation with a control group
- [ ] At least three testable hypotheses
- [ ] Target mismatch recognised
- [ ] Guard metric added to the release process

## 8. Serving concept for three workloads

*Design decision · Advanced · GPU and scale*

**Problem**

One company has (a) a chat assistant with peaks of 25 requests per second between 9:00 and 17:00, (b) nightly summaries of 200,000 documents, (c) a fraud score in checkout with a 50 ms limit and 400 requests per second. It owns a Kubernetes cluster and may rent GPUs. Design the serving.

**Expected result**

Different serving modes, capacity estimates, scaling signals, isolation and failure behaviour.

**Validation criteria**

- [ ] Fraud scoring isolated and without GPU
- [ ] Concurrency calculated for chat
- [ ] Night work uses idle capacity with priorities
- [ ] Failure behaviour for each workload
