# Solutions — Module 14: Production AI Engineering and MLOps

## 1. Drift monitor with PSI

*Coding challenge*

**Reference solution**

```python
import math
from bisect import bisect_right


def bin_edges(reference, bins=10):
    ordered = sorted(reference)
    return sorted({ordered[len(ordered) * i // bins] for i in range(1, bins)})


def _shares(values, edges):
    counts = [0] * (len(edges) + 1)
    for value in values:
        counts[bisect_right(edges, value)] += 1
    return [max(c / len(values), 1e-4) for c in counts]


def psi(reference, current, edges):
    pairs = zip(_shares(reference, edges), _shares(current, edges))
    return sum((c - r) * math.log(c / r) for r, c in pairs)


def monitor(reference, current, bins=10, warn=0.1, alert=0.25, min_n=100):
    report = {}
    for name, ref in reference.items():
        now = current.get(name, [])
        if len(now) < min_n:
            report[name] = {"status": "insufficient", "psi": None}
            continue
        value = psi(ref, now, bin_edges(ref, bins))
        status = "alert" if value >= alert else "warn" if value >= warn else "ok"
        report[name] = {"status": status, "psi": round(value, 3)}
    return report
```

**Explanation**

Quantile bins give each bin the same reference share, so all parts of the distribution count equally. The minimum sample prevents alerts from noise. The thresholds 0.1 and 0.25 are conventions and not laws: calibrate them with normal weeks from your own history.

## 2. Circuit breaker for a slow or failing model

*Coding challenge*

**Reference solution**

```python
from collections import deque


class Open(Exception):
    pass


class Breaker:
    def __init__(self, threshold, window, cooldown, slow, clock):
        self.threshold, self.cooldown, self.slow, self.clock = threshold, cooldown, slow, clock
        self.recent = deque(maxlen=window)
        self.opened_at = None

    @property
    def state(self):
        if self.opened_at is None:
            return "closed"
        return "half-open" if self.clock() - self.opened_at >= self.cooldown else "open"

    def _record(self, failed, trial):
        if trial:
            self.recent.clear()
            self.opened_at = self.clock() if failed else None
            return
        self.recent.append(failed)
        if len(self.recent) == self.recent.maxlen and sum(self.recent) >= self.threshold:
            self.opened_at = self.clock()

    def call(self, func):
        state = self.state
        if state == "open":
            raise Open("circuit is open")
        try:
            result, duration = func()
        except Exception:
            self._record(True, state == "half-open")
            raise
        self._record(duration > self.slow, state == "half-open")
        return result
```

**Explanation**

Error-only breakers miss the most frequent failure of model providers: slowness. Counting slow calls as failures protects the latency of your own service. In production you also share the state or keep it per instance deliberately, and limit the trial to one concurrent call.

## 3. Capacity planner for inference

*Coding challenge*

**Reference solution**

```python
import heapq
import math


def replicas(rate, duration, slots, target=0.7, spare=1):
    return math.ceil(round(rate * duration / (slots * target), 9)) + spare


def simulate(arrivals, duration, servers, max_queue):
    free_at = [0.0] * servers
    heapq.heapify(free_at)
    starts, waits, rejected = [], [], 0
    for arrival in arrivals:
        waiting = sum(start > arrival for start in starts[-max_queue - 1:]) if max_queue >= 0 else 0
        if free_at[0] > arrival and waiting >= max_queue:
            rejected += 1
            continue
        start = max(arrival, heapq.heappop(free_at))
        heapq.heappush(free_at, start + duration)
        starts.append(start)
        waits.append(start - arrival)
    latencies = sorted(w + duration for w in waits)
    return {
        "served": len(waits),
        "rejected": rejected,
        "max_wait": round(max(waits), 2) if waits else 0.0,
        "p95_latency": round(latencies[math.ceil(0.95 * len(latencies)) - 1], 2) if waits else 0.0,
    }
```

**Explanation**

10 requests per second × 2 seconds means 20 busy slots. With 14 slots, an endless queue makes everyone wait longer and longer, while a short queue rejects some requests and keeps the latency of the others stable. That is the argument for admission control in numbers.

## 4. Sticky assignment and canary share

*Output prediction*

**Output**

```text
close to 10%: True
early users stay in the new group: True
same users hit by the next experiment, about 10%: True
without a new salt, the same users are always first: True
```

**Explanation**

Hashing gives each user a fixed bucket, so raising the share only adds users and nobody flips back. A new salt reshuffles the buckets, which spreads risk and prevents one group from carrying effects of earlier experiments. Without it, the same 10% would always be the test subjects.

## 5. The inference service that dies under load

*Debugging exercise*

**Reference solution**

```python
import threading
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel

MODEL_VERSION = "demo-1"
state = {"model": None}
slots = threading.BoundedSemaphore(8)


def load():
    time.sleep(0.2)
    model = lambda text: text.upper()
    assert model("warm up") == "WARM UP"
    state["model"] = model


@asynccontextmanager
async def lifespan(app):
    thread = threading.Thread(target=load, daemon=True)
    thread.start()
    yield
    thread.join()


app = FastAPI(lifespan=lifespan)


class Body(BaseModel):
    text: str


@app.get("/live")
async def live():
    return {"status": "alive"}


@app.get("/ready")
async def ready(response: Response):
    if state["model"] is None:
        response.status_code = 503
        return {"status": "loading"}
    return {"status": "ready", "model_version": MODEL_VERSION}


@app.post("/predict")
def predict(body: Body):
    if state["model"] is None:
        raise HTTPException(503, "model is loading")
    if not slots.acquire(blocking=False):
        raise HTTPException(429, "busy, please retry", headers={"Retry-After": "1"})
    try:
        time.sleep(0.05)
        return {"result": state["model"](body.text), "model_version": MODEL_VERSION}
    finally:
        slots.release()
```

**Explanation**

1. Request data is kept in a module-level dictionary, so concurrent requests can overwrite each other; use local variables. 2. Blocking work in an `async def` route stops all requests; a plain `def` runs in the thread pool. 3. The model is loaded in the first request, and readiness always says ok; load at start-up in the background and report 503 until a test inference succeeds. 4. There is no limit, so overload grows without control; a bounded semaphore returns 429 early. The version in the response makes later analysis possible.

## 6. Train, gate, register, serve

*Implementation task*

**Model answer**

Each step reads and writes explicit artefacts in a run folder: validation report, model with preprocessing, metrics per segment, and a manifest with git commit, data hash, library versions and parameters. `evaluate` always scores champion and candidate on the same frozen test set. `promote` writes a new alias entry and keeps the history, so rollback is another alias change. The service polls the alias or receives a reload signal, loads the new model beside the old one, runs a test inference and then swaps the reference. A GitHub Actions workflow runs the steps in order, uploads the reports and asks for manual approval before promotion to production.

**Explanation**

The gates are ordinary code with exit codes. The alias separates "which model exists" from "which model serves", which makes promotion and rollback the same simple operation.

## 7. Revenue falls, all metrics are green

*Scenario*

**Model answer**

First decide with product whether the loss justifies an immediate rollback; a −6% effect on revenue normally does, at least back to a 50/50 split so that the effect can be measured. Hypotheses: 1. The model optimises clicks and recommends cheap or curiosity items; compare price and margin distribution of recommendations. 2. Another cause in the same period, such as season, price changes or a checkout error; the parallel old-model group answers this. 3. A segment effect, for example on mobile; compare by segment. 4. Cannibalisation: recommended items replace larger purchases. The likely cause is the first one, a wrong target. Corrections: use expected value (probability × margin) or a multi-objective ranking, define revenue per session as a guard metric in the canary, run A/B tests with business metrics before full release, and keep a small permanent control group. Drift monitors were right: the data did not change; the objective was wrong.

**Explanation**

Technical health and proxy metrics can both be good while the product gets worse. The guard metric must be the thing the business cares about.

## 8. Serving concept for three workloads

*Design decision*

**Model answer**

(c) Gradient boosting on CPU with at least three replicas in different zones, features from a low-latency store, autoscaling by request rate, 30 ms internal timeout, and fallback to rules if it fails; no GPU and no shared resources with the LLM. (a) LLM server with continuous batching: 25 requests per second × 5 seconds = 125 concurrent sequences; at 24 per GPU and a 70% target this is 8 replicas at peak and 2 at night; scale on waiting requests and by schedule at 8:30 because starts take minutes; streaming, admission control and a smaller model when overloaded. (b) Queue with checkpoints that runs from 20:00 to 6:00 on the GPUs that (a) does not need; 200,000 documents in 10 hours = 5.6 per second, so check throughput in tokens; use lower priority, so the chat keeps its slots, and spot capacity as reserve. Common: model registry, tracing, cost per workload, quotas and runbooks. Alternative for (a) and (b): compare with an API price using the real token volume before renting GPUs.

**Explanation**

The three workloads have opposite requirements. Sharing is useful only where the peaks are at different times and priorities are enforced.
