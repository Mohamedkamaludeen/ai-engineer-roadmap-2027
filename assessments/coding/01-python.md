# Practical tasks — Module 01: Python Programming for AI Engineering

Solutions and explanations: `assessments/answer-keys/coding/01-python.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Tuple records and summaries

*Coding challenge · Beginner · Collections*

Folder: `assessments/coding/exercises/01-python/p01_tuple_records/`

**Problem**

Sensor readings arrive as tuples `(sensor_id, temperature, humidity)`. Write `summarise(readings)` returning a dictionary that maps each sensor id to a tuple `(count, average_temperature, max_humidity)`. Round the average to 2 decimals. Use tuple unpacking, not index access.

**Input**

A list of 3-tuples `(str, float, float)`. It may be empty.

**Constraints**

- Do not use external libraries
- Keep sensors in first-seen order
- Do not modify the input

**Starter code**

```python
def summarise(readings):
    """Map sensor_id -> (count, average_temperature, max_humidity)."""
    raise NotImplementedError
```

**Demo program**

```python
readings = [("s1", 21.0, 45.0), ("s2", 19.5, 60.0), ("s1", 22.5, 41.0), ("s2", 18.0, 63.5)]
for sensor, stats in summarise(readings).items():
    print(sensor, stats)
```

**Expected output of the demo**

```text
s1 (2, 21.75, 45.0)
s2 (2, 18.75, 63.5)
```

**Edge cases**

- Empty input returns an empty dictionary
- A sensor with one reading
- Negative temperatures

**Validation criteria**

- [ ] All tests pass
- [ ] Unpacking is used in the loop header
- [ ] You can explain what `zip(*rows)` does

## 2. Streaming batches with a generator

*Coding challenge · Intermediate · Iterators, generators and context managers*

Folder: `assessments/coding/exercises/01-python/p02_streaming_batches/`

**Problem**

Embedding APIs accept a limited number of texts and a limited number of characters per request. Write a generator `batched_by_size(texts, max_items, max_chars)` that yields lists of texts. Each batch has at most `max_items` texts and at most `max_chars` total characters. A single text longer than `max_chars` raises `ValueError`.

**Input**

Any iterable of strings (including a generator), and two positive integers.

**Constraints**

- Must work on a generator without turning it into a list first
- Must preserve order
- Must never yield an empty list

**Starter code**

```python
from collections.abc import Iterable, Iterator


def batched_by_size(texts: Iterable[str], max_items: int, max_chars: int) -> Iterator[list[str]]:
    raise NotImplementedError
    yield []
```

**Demo program**

```python
docs = ["alpha", "beta", "gamma", "delta", "epsilon"]
for number, batch in enumerate(batched_by_size(docs, max_items=3, max_chars=12), start=1):
    print(number, batch, sum(map(len, batch)))
```

**Expected output of the demo**

```text
1 ['alpha', 'beta'] 9
2 ['gamma', 'delta'] 10
3 ['epsilon'] 7
```

**Edge cases**

- Empty iterable
- A batch that fits exactly
- An infinite generator
- An oversized single text

**Validation criteria**

- [ ] All tests pass, including the infinite-input test
- [ ] No call to `list(texts)` or `len(texts)`
- [ ] You can explain why the error is raised during iteration rather than when the function is called

## 3. Concurrency-limited async calls with retry

*Coding challenge · Advanced · Async and concurrency*

Folder: `assessments/coding/exercises/01-python/p03_concurrency_limited/`

**Problem**

Write `gather_limited(funcs, limit, retries)` where `funcs` is a list of zero-argument async functions. Run them with at most `limit` in flight. Retry a call up to `retries` extra times when it raises `TransientError`. Return results in input order. If a call still fails, place the exception object in the result list instead of raising.

**Input**

A list of async callables, a positive `limit`, and a non-negative `retries`.

**Constraints**

- Use only the standard library
- Never exceed `limit` concurrent calls
- Other exception types are not retried

**Starter code**

```python
import asyncio


class TransientError(Exception):
    pass


async def gather_limited(funcs, limit, retries=2):
    raise NotImplementedError
```

**Demo program**

```python
attempts = {"b": 0}

async def a():
    return "A done"

async def b():
    attempts["b"] += 1
    if attempts["b"] < 2:
        raise TransientError("rate limited")
    return f"B done after {attempts['b']} attempts"

async def c():
    raise ValueError("bad request")

for item in asyncio.run(gather_limited([a, b, c], limit=2)):
    print(repr(item))
```

**Expected output of the demo**

```text
'A done'
'B done after 2 attempts'
ValueError('bad request')
```

**Edge cases**

- Empty list of functions
- A call that always fails
- A non-transient error, which must not be retried

**Validation criteria**

- [ ] All tests pass
- [ ] The backoff sleep happens outside the semaphore
- [ ] You can explain how `asyncio.TaskGroup` would behave differently on failure

## 4. Closures, defaults and identity

*Output prediction · Intermediate · Functions*

Folder: `assessments/coding/exercises/01-python/p04_closures_defaults/`

**Problem**

Write down the exact output before running the program. Then run it and explain every line you got wrong.

**Program**

```python
def log(message, history=[]):
    history.append(message)
    return len(history)


print(log("a"), log("b"), log("c", []))

functions = [lambda x: x * n for n in (1, 2, 3)]
print([f(10) for f in functions])

grid = [[0] * 2] * 2
grid[0][1] = 7
print(grid)

first = (1, [2, 3])
second = (1, [2, 3])
print(first == second, first is second, first[1] is second[1])

numbers = iter([1, 2, 3, 4])
print(list(zip(numbers, numbers)))
```

**Validation criteria**

- [ ] At least four of five lines predicted correctly
- [ ] You can fix the first three behaviours

## 5. The shrinking dataset

*Debugging exercise · Intermediate · Errors, files and data formats*

Folder: `assessments/coding/exercises/01-python/p05_the_shrinking/`

**Problem**

This loader should keep every valid row and report rejects. It returns too few rows, reports zero rejects and crashes on the second call. Find and fix all four defects.

**Program**

```python
import json


def load(lines, rejects=[]):
    rows = []
    for line in lines:
        try:
            record = json.loads(line)
            if record["score"]:
                rows.append(record)
        except:
            rejects.append
    return rows, len(rejects)


if __name__ == "__main__":
    data = ['{"id": 1, "score": 0}', '{"id": 2, "score": 5}', "not json", '{"id": 3}']
    stream = (line for line in data)
    print(load(stream))
    print(load(stream))
```

**Validation criteria**

- [ ] Both tests pass
- [ ] The fix catches only the expected exceptions
- [ ] You can explain why the second call to the original returned an empty list

## 6. Package a command-line tool

*Implementation task · Intermediate · Performance, memory and packaging*

**Problem**

Turn one of your coding solutions into an installable package called `sensorkit` with a console command `sensorkit summarise readings.csv`. Include type hints, tests, a formatter and a type checker.

**Expected result**

A fresh virtual environment can run `pip install .` and then the command from any folder. `pytest` passes, the type checker reports no errors, and a missing file prints a clear message to stderr with exit code 2 rather than a traceback.

**Validation criteria**

- [ ] Installs into a clean environment
- [ ] The CLI returns non-zero on errors
- [ ] Core logic has no file or print calls
- [ ] Type checker passes with no ignored errors in your code

## 7. The slow summarisation service

*Scenario · Advanced · Async and concurrency*

**Problem**

A FastAPI service summarises documents through an external model. It handles one request in 2 seconds, but 20 simultaneous requests take 40 seconds. CPU is at 5%. The route is `async def` and uses the synchronous version of the provider SDK. Explain the cause, propose two fixes and describe how you would prove the improvement.

**Expected result**

You identify a blocked event loop from the evidence (latency grows linearly with concurrency at low CPU), give at least two valid fixes with their trade-offs, and describe a load test with numbers.

**Validation criteria**

- [ ] Root cause stated with the supporting arithmetic
- [ ] At least two fixes with trade-offs
- [ ] A measurable before/after test
- [ ] Mentions provider rate limits or concurrency caps

## 8. Dict, dataclass or Pydantic?

*Design decision · Intermediate · Object-oriented Python*

**Problem**

Your ingestion pipeline has four stages: receive JSON from a partner, normalise it, enrich it with model output, and write to a database. The team passes plain dictionaries everywhere and regularly hits KeyError in stage four. Decide which representation to use at each stage and justify it.

**Expected result**

A stage-by-stage decision that validates at trust boundaries, uses light typed objects internally, and says what happens to invalid records.

**Validation criteria**

- [ ] Identifies two trust boundaries: partner input and model output
- [ ] States a policy for invalid records
- [ ] Avoids validating everything everywhere
