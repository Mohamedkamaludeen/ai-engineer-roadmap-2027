# Practical tasks — Module 19: AI Engineer Interview and Career Preparation

Solutions and explanations: `assessments/answer-keys/coding/19-interview-preparation.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. LRU cache with expiry

*Coding challenge · Beginner · Coding interviews*

Folder: `assessments/coding/exercises/19-interview-preparation/p01_lru_cache/`

**Problem**

Implement `LRUCache(capacity, ttl, clock)` with `get(key)` (returns None if missing or expired) and `put(key, value)`. When full, remove the least recently used entry. Expired entries do not count as present and are removed when they are found. Both operations must run in O(1). `len(cache)` returns the number of stored entries.

**Input**

A positive capacity, time to live in seconds, and a clock function.

**Constraints**

- `get` marks an entry as recently used but does not extend its lifetime
- `put` on an existing key updates value and lifetime

**Starter code**

```python
class LRUCache:
    def __init__(self, capacity, ttl, clock):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError
```

**Demo program**

```python
time_now = [0]
cache = LRUCache(2, ttl=60, clock=lambda: time_now[0])
cache.put("q1", "answer 1")
cache.put("q2", "answer 2")
cache.get("q1")
cache.put("q3", "answer 3")
print([cache.get(k) for k in ("q1", "q2", "q3")])
time_now[0] = 61
print(cache.get("q1"), len(cache))
```

**Expected output of the demo**

```text
['answer 1', None, 'answer 3']
None 1
```

**Edge cases**

- Value 0 or empty string
- Expired entry at full capacity
- Update of an existing key

**Validation criteria**

- [ ] Solved in under 20 minutes
- [ ] You explained complexity and edge cases aloud

## 2. Sessionise events and compute a funnel

*Coding challenge · Intermediate · Coding interviews*

Folder: `assessments/coding/exercises/19-interview-preparation/p02_sessionise_events/`

**Problem**

Write `sessions(events, gap)` where events are `(user, time, action)` in any order. A new session starts if more than `gap` seconds passed since the user's previous event. Return a list of `(user, start, [actions])` sorted by user and start. Write `funnel(session_list, steps)`, returning the number of sessions that reach each step in order (other actions in between are allowed).

**Input**

A list of tuples, an integer, and a list of step names.

**Constraints**

- O(n log n)
- Events with equal time keep their input order

**Starter code**

```python
def sessions(events, gap):
    raise NotImplementedError


def funnel(session_list, steps):
    raise NotImplementedError
```

**Demo program**

```python
events = [("ana", 0, "ask"), ("ana", 20, "answer"), ("ana", 45, "copy"), ("bob", 10, "ask"), ("bob", 30, "answer"),
          ("ana", 9000, "ask"), ("cem", 50, "ask")]
table = sessions(events, gap=1800)
for row in table:
    print(row)
print(dict(zip(["ask", "answer", "copy"], funnel(table, ["ask", "answer", "copy"]))))
```

**Expected output of the demo**

```text
('ana', 0, ['ask', 'answer', 'copy'])
('ana', 9000, ['ask'])
('bob', 10, ['ask', 'answer'])
('cem', 50, ['ask'])
{'ask': 4, 'answer': 2, 'copy': 1}
```

**Edge cases**

- Gap exactly at the limit
- Unsorted input
- Steps in the wrong order

**Validation criteria**

- [ ] Solved in under 25 minutes with tests
- [ ] You can write the SQL version

## 3. Order a pipeline and find cycles

*Coding challenge · Intermediate · Coding interviews*

Folder: `assessments/coding/exercises/19-interview-preparation/p03_order_a_pipeline/`

**Problem**

Write `plan(tasks)`, where `tasks` maps a task to the list of tasks it depends on. Return a list of stages. Each stage is a sorted list of tasks that can run in parallel, and all dependencies are in earlier stages (as early as possible). Dependencies that are not keys count as tasks without dependencies. Raise `ValueError` with the message `"cycle: a, b"` listing the sorted tasks that cannot be ordered.

**Input**

A dictionary of lists.

**Constraints**

- O(V + E) apart from sorting
- Do not modify the input

**Starter code**

```python
def plan(tasks):
    raise NotImplementedError
```

**Demo program**

```python
pipeline = {
    "embed": ["chunk"], "chunk": ["parse"], "parse": ["download"], "permissions": ["download"],
    "index": ["embed", "permissions"], "evaluate": ["index", "test set"],
}
for number, stage in enumerate(plan(pipeline), start=1):
    print(number, stage)
try:
    plan({"plan": ["review"], "review": ["plan"], "start": []})
except ValueError as exc:
    print(exc)
```

**Expected output of the demo**

```text
1 ['download', 'test set']
2 ['parse', 'permissions']
3 ['chunk']
4 ['embed']
5 ['index']
6 ['evaluate']
cycle: plan, review
```

**Edge cases**

- Task that depends on itself
- Dependency without its own entry
- Independent tasks

**Validation criteria**

- [ ] Solved in under 25 minutes
- [ ] You can explain the complexity

## 4. Quick-fire theory numbers

*Output prediction · Intermediate · Theory interviews*

Folder: `assessments/coding/exercises/19-interview-preparation/p04_quick_fire_theory/`

**Problem**

Answer each item in under 20 seconds, then run the program.

**Program**

```python
import math

print("1. parameters of Linear(768, 3072) with bias:", 768 * 3072 + 3072)
print("2. initial loss for 50,000 classes:", round(math.log(50_000), 2))
print("3. F1 for precision 0.5 and recall 1.0:", round(2 * 0.5 * 1 / 1.5, 3))
print("4. raw vectors, 10M x 768 float32 in GB:", round(10e6 * 768 * 4 / 1e9, 1))
print("5. P(at least one error) for 20 steps at 1%:", round(1 - 0.99**20, 3))
print("6. standard error of an accuracy of 0.9 with n=400:", round(math.sqrt(0.9 * 0.1 / 400), 4))
print("7. LoRA parameters, r=8, 4096x4096:", 8 * (4096 + 4096))
print("8. attention scores for 2,000 tokens, 12 heads, 12 layers:", f"{2000**2 * 12 * 12:,}")
```

**Validation criteria**

- [ ] At least six of eight within 10%
- [ ] You can explain the formula of each line

## 5. Code review under time pressure

*Debugging exercise · Intermediate · Coding interviews*

Folder: `assessments/coding/exercises/19-interview-preparation/p05_code_review_under/`

**Problem**

You have 15 minutes. This function from a candidate's repository should return the IDs of near-duplicate documents. Find the bugs and the performance problem, and explain them as in an interview.

**Program**

```python
def near_duplicates(docs, threshold=0.8):
    result = []
    for i in range(len(docs)):
        for j in range(len(docs)):
            a = docs[i]["text"].split(" ")
            b = docs[j]["text"].split(" ")
            same = [w for w in a if w in b]
            if len(same) / len(a) > threshold:
                result.append((docs[i]["id"], docs[j]["id"]))
    return result
```

**Validation criteria**

- [ ] Tests pass
- [ ] You named the scaling solution without being asked

## 6. Portfolio and story package

*Implementation task · Intermediate · Presenting yourself*

**Problem**

Create a package for applications: one-page resume, profile text, a two-minute and a ten-minute script for two projects, and six behavioural stories. Have them reviewed by one engineer and one person outside technology.

**Expected result**

All statements have evidence, the scripts stay within the time, and the non-technical reviewer can repeat what your projects do.

**Validation criteria**

- [ ] Every number is measured
- [ ] Scripts within the time limit
- [ ] Two reviews incorporated
- [ ] No skill listed that you cannot defend

## 7. Incident interview: the silent quality drop

*Scenario · Advanced · Design and incident interviews*

**Problem**

Role play for 20 minutes: "Since yesterday evening, the share of 'I could not find this' answers in our HR assistant rose from 8% to 31%. No deployment happened. Latency and errors are normal." Answer aloud, and ask for the data that you need.

**Expected result**

A structured investigation with prioritised hypotheses, quick limitation, communication and prevention.

**Validation criteria**

- [ ] Data and permission changes considered
- [ ] Comparison of traces before and after
- [ ] Quick mitigation named
- [ ] Specific prevention

## 8. Your personal preparation plan

*Design decision · Intermediate · Understanding the process*

**Problem**

You have an interview loop in four weeks: coding, ML and LLM theory, system design, project discussion, behavioural. You work full-time. Design a plan based on a gap analysis, with measurable checkpoints and a rule for what you leave out.

**Expected result**

A plan with priorities, weekly goals, mock interviews, and evidence for progress.

**Validation criteria**

- [ ] Based on a recorded self-test
- [ ] Measurable checkpoints
- [ ] At least two mock interviews
- [ ] Explicit list of things to leave out
