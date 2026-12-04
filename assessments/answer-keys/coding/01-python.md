# Solutions — Module 01: Python Programming for AI Engineering

## 1. Tuple records and summaries

*Coding challenge*

**Reference solution**

```python
def summarise(readings):
    """Map sensor_id -> (count, average_temperature, max_humidity)."""
    grouped: dict[str, list[tuple[float, float]]] = {}
    for sensor_id, temperature, humidity in readings:
        grouped.setdefault(sensor_id, []).append((temperature, humidity))
    summary = {}
    for sensor_id, rows in grouped.items():
        temperatures, humidities = zip(*rows)
        summary[sensor_id] = (
            len(rows),
            round(sum(temperatures) / len(rows), 2),
            max(humidities),
        )
    return summary
```

**Explanation**

`setdefault` groups rows in one pass. `zip(*rows)` transposes a list of pairs into two tuples, which is the idiomatic way to separate columns. Returning a tuple signals that the summary is a fixed-shape record.

## 2. Streaming batches with a generator

*Coding challenge*

**Reference solution**

```python
from collections.abc import Iterable, Iterator


def batched_by_size(texts: Iterable[str], max_items: int, max_chars: int) -> Iterator[list[str]]:
    batch: list[str] = []
    used = 0
    for text in texts:
        size = len(text)
        if size > max_chars:
            raise ValueError(f"text of {size} characters exceeds max_chars={max_chars}")
        if batch and (len(batch) == max_items or used + size > max_chars):
            yield batch
            batch, used = [], 0
        batch.append(text)
        used += size
    if batch:
        yield batch
```

**Explanation**

The limit check happens before adding the new text, so a batch never overflows. The final `if batch` yields the remainder and prevents an empty list. Because it is a generator, the function holds only one batch in memory.

## 3. Concurrency-limited async calls with retry

*Coding challenge*

**Reference solution**

```python
import asyncio


class TransientError(Exception):
    pass


async def gather_limited(funcs, limit, retries=2):
    gate = asyncio.Semaphore(limit)

    async def run(func):
        for attempt in range(retries + 1):
            async with gate:
                try:
                    return await func()
                except TransientError as exc:
                    if attempt == retries:
                        return exc
                except Exception as exc:
                    return exc
            await asyncio.sleep(0.001 * 2**attempt)

    return await asyncio.gather(*(run(f) for f in funcs))
```

**Explanation**

The semaphore is released before the backoff sleep, so a waiting call does not hold a slot. Returning exceptions instead of raising lets one failure leave the rest of the batch intact. This is the core of every bulk embedding or evaluation runner you will write later.

## 4. Closures, defaults and identity

*Output prediction*

**Output**

```text
1 2 1
[30, 30, 30]
[[0, 7], [0, 7]]
True False False
[(1, 2), (3, 4)]
```

**Explanation**

The default list persists between calls until a list is passed explicitly. All lambdas read `n` when they are called, after the loop ended at 3. Repeating a list repeats references, so both rows change. The tuples are equal but are separate objects holding separate lists. Passing the same iterator twice to `zip` consumes it in pairs.

## 5. The shrinking dataset

*Debugging exercise*

**Reference solution**

```python
import json


def load(lines):
    rows, rejects = [], []
    for number, line in enumerate(lines, start=1):
        try:
            record = json.loads(line)
            score = record["score"]
        except (json.JSONDecodeError, KeyError) as exc:
            rejects.append((number, type(exc).__name__))
            continue
        if score is not None:
            rows.append(record)
    return rows, rejects


if __name__ == "__main__":
    data = ['{"id": 1, "score": 0}', '{"id": 2, "score": 5}', "not json", '{"id": 3}']
    print(load(data))
    print(load(iter(data)))
```

**Output of the corrected program**

```text
([{'id': 1, 'score': 0}, {'id': 2, 'score': 5}], [(3, 'JSONDecodeError'), (4, 'KeyError')])
([{'id': 1, 'score': 0}, {'id': 2, 'score': 5}], [(3, 'JSONDecodeError'), (4, 'KeyError')])
```

**Explanation**

1. `if record["score"]` drops a legitimate score of 0 because 0 is falsy. 2. `rejects.append` without parentheses never runs. 3. The bare `except` hides which error occurred and would also swallow Ctrl+C. 4. The mutable default would accumulate rejects across calls. The caller's generator is also exhausted after the first call, so a second pass returns nothing; pass a list or recreate the generator.

## 6. Package a command-line tool

*Implementation task*

**Model answer**

Use this layout: `pyproject.toml`, `src/sensorkit/__init__.py`, `src/sensorkit/core.py` (pure functions), `src/sensorkit/cli.py` (argparse, file handling, exit codes) and `tests/`. In `pyproject.toml` declare the build backend, the project metadata, `requires-python`, a `[project.scripts]` entry `sensorkit = "sensorkit.cli:main"` and a `dev` extra with pytest, a linter and a type checker. `main()` returns an integer so it can be tested without spawning a process, and catches `FileNotFoundError` to print the message and return 2.

**Explanation**

Keeping `core.py` free of I/O means most tests need no files. The console entry point is generated by the installer, which is why the command works from anywhere once the environment is active.

## 7. The slow summarisation service

*Scenario*

**Model answer**

Cause: the synchronous SDK call blocks the single event loop thread, so requests run one after another (20 × 2 s = 40 s). Fix A: use the provider's async client and await it, with a shared client for connection pooling. Fix B: keep the sync SDK but declare the route with plain `def`, so FastAPI runs it in its thread pool, or wrap the call in `asyncio.to_thread`. This is simple but limited by thread pool size. Fix C: more worker processes, which only multiplies the same limit. Proof: run 20 concurrent requests before and after, and expect total time near 2–3 seconds unless the provider's rate limit applies. Add a semaphore so that you do not exceed that limit, a timeout, and an event-loop lag metric so it cannot regress unnoticed.

**Explanation**

Low CPU with latency proportional to concurrency is the signature of serialised waiting. The fix is about where the wait happens, not about more hardware.

## 8. Dict, dataclass or Pydantic?

*Design decision*

**Model answer**

Stage 1: a Pydantic model with strict types on amounts and identifiers, because this is an untrusted boundary; invalid records go to a reject store with the error list. Stage 2: convert to a frozen dataclass that represents the internal domain, so later stages cannot mutate shared data. Stage 3: parse the model output into its own Pydantic model, because model output is also untrusted input; on failure retry once with the error message, then mark the record for review. Stage 4: map explicitly from the dataclass to the database row so that a schema change shows up as a type error. Do not validate the same object at every stage: it costs time and hides where the trust boundary is.

**Explanation**

The KeyErrors came from discovering missing fields far from where they entered. Validation at the edge moves the failure to the place where the cause is visible.
