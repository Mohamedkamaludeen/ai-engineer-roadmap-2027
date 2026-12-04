# Solutions — Module 19: AI Engineer Interview and Career Preparation

## 1. LRU cache with expiry

*Coding challenge*

**Reference solution**

```python
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity, ttl, clock):
        self.capacity, self.ttl, self.clock = capacity, ttl, clock
        self.items = OrderedDict()

    def get(self, key):
        if key not in self.items:
            return None
        value, expires = self.items[key]
        if self.clock() >= expires:
            del self.items[key]
            return None
        self.items.move_to_end(key)
        return value

    def put(self, key, value):
        self.items[key] = (value, self.clock() + self.ttl)
        self.items.move_to_end(key)
        if len(self.items) > self.capacity:
            self.items.popitem(last=False)

    def __len__(self):
        return len(self.items)
```

**Explanation**

`OrderedDict` combines a hash map with a linked list, which gives O(1) for both operations. Checking `key not in items` instead of the value handles falsy values. In the interview, mention how you would make it thread-safe, and that a distributed cache needs a shared store.

## 2. Sessionise events and compute a funnel

*Coding challenge*

**Reference solution**

```python
def sessions(events, gap):
    result, last = [], {}
    for user, time, action in sorted(events, key=lambda e: (e[0], e[1])):
        if user not in last or time - last[user] > gap:
            result.append((user, time, []))
        result[-1][2].append(action)
        last[user] = time
    return result


def funnel(session_list, steps):
    counts = [0] * len(steps)
    for _, _, actions in session_list:
        position = 0
        for action in actions:
            if position < len(steps) and action == steps[position]:
                counts[position] += 1
                position += 1
    return counts
```

**Explanation**

Sorting by user and time makes one linear pass sufficient. Python's sort is stable, so equal times keep their order. In SQL, the same logic uses LAG to find gaps and a running sum to number the sessions.

## 3. Order a pipeline and find cycles

*Coding challenge*

**Reference solution**

```python
def plan(tasks):
    waiting = {name: set(deps) for name, deps in tasks.items()}
    for deps in tasks.values():
        for name in deps:
            waiting.setdefault(name, set())
    dependents = {}
    for name, deps in waiting.items():
        for dep in deps:
            dependents.setdefault(dep, []).append(name)
    missing = {name: len(deps) for name, deps in waiting.items()}
    stage = sorted(name for name, count in missing.items() if count == 0)
    stages, done = [], 0
    while stage:
        stages.append(stage)
        done += len(stage)
        following = []
        for name in stage:
            for child in dependents.get(name, []):
                missing[child] -= 1
                if missing[child] == 0:
                    following.append(child)
        stage = sorted(following)
    if done < len(missing):
        raise ValueError("cycle: " + ", ".join(sorted(n for n, c in missing.items() if c > 0)))
    return stages
```

**Explanation**

Counting open dependencies (Kahn's algorithm) releases tasks level by level, which directly gives the parallel stages. Tasks that are never released belong to a cycle or depend on one. The same logic runs in orchestrators and agent planners.

## 4. Quick-fire theory numbers

*Output prediction*

**Output**

```text
1. parameters of Linear(768, 3072) with bias: 2362368
2. initial loss for 50,000 classes: 10.82
3. F1 for precision 0.5 and recall 1.0: 0.667
4. raw vectors, 10M x 768 float32 in GB: 30.7
5. P(at least one error) for 20 steps at 1%: 0.182
6. standard error of an accuracy of 0.9 with n=400: 0.015
7. LoRA parameters, r=8, 4096x4096: 65536
8. attention scores for 2,000 tokens, 12 heads, 12 layers: 576,000,000
```

**Explanation**

These small calculations appear as follow-up questions, because they show whether you understand the size of things. Practise the method (which quantities multiply) and round generously; nobody expects exact digits.

## 5. Code review under time pressure

*Debugging exercise*

**Reference solution**

```python
from itertools import combinations


def near_duplicates(docs, threshold=0.8):
    """Pairs with Jaccard similarity of word sets >= threshold, each pair once."""
    words = {d["id"]: frozenset(d["text"].lower().split()) for d in docs}
    result = []
    for (id_a, a), (id_b, b) in combinations(words.items(), 2):
        if not a or not b:
            continue
        if min(len(a), len(b)) < threshold * max(len(a), len(b)):
            continue
        if len(a & b) / len(a | b) >= threshold:
            result.append((id_a, id_b))
    return result


if __name__ == "__main__":
    docs = [{"id": 1, "text": "Reset your password now"}, {"id": 2, "text": "reset your  password now"},
            {"id": 3, "text": "reset"}, {"id": 4, "text": ""}]
    print(near_duplicates(docs))
```

**Output of the corrected program**

```text
[(1, 2)]
```

**Explanation**

1. Each document is compared with itself and each pair twice. 2. The measure divides by the first document only, so a one-word text is a "duplicate" of any text that contains the word. 3. Repeated words are counted several times. 4. An empty text gives an error or a wrong result, because splitting by one space creates empty strings. 5. Performance: texts are split again for each pair and `in` searches a list, so it is cubic in effect. Sets and one-time preparation help; for millions of documents use MinHash with locality-sensitive hashing or embeddings with an index.

## 6. Portfolio and story package

*Implementation task*

**Model answer**

Collect evidence first: evaluation reports, latency and cost numbers, repository links and diagrams. Write achievement statements in the form action, object, effect, method. Keep only skills that you can discuss for ten minutes. Structure project scripts as problem, constraint, decision, result, limit, and put the demo second, since it may fail. Choose stories that cover failure, conflict, leadership, ambiguity, technical depth and saying no, and end each with what changed afterwards. Reviewers mark unsupported claims, jargon and gaps. Record yourself once and remove filler sentences.

**Explanation**

Preparing evidence first prevents exaggeration and makes follow-up questions pleasant instead of dangerous.

## 7. Incident interview: the silent quality drop

*Scenario*

**Model answer**

Impact: how many users, since when exactly, all topics or some? Limit: show a notice and the search results, so that people are not blocked. Evidence: compare traces from before and after for the same questions, look at the number and scores of retrieved passages. Hypotheses: 1. Ingestion deleted or replaced documents at night (check chunk counts by source). 2. A permission synchronisation failed and filters remove everything (compare users with different groups). 3. The embedding or model provider changed something (test fixed reference questions). 4. A real change in questions, such as a new company announcement that is not documented (look at topics). Example finding: the nightly job received an empty export and marked 60% of the documents as deleted. Fix: restore the previous index version through the alias, and repeat the import with correct data. Prevention: stop if more than 10% of documents would be deleted, alert for chunk counts and for the "not found" rate, and run 20 reference questions after each index change. Communicate start, cause, effect and measures to HR and users.

**Explanation**

"No deployment" does not mean "no change": data, permissions, providers and users change too. The interviewer looks for your order of work and the questions you ask.

## 8. Your personal preparation plan

*Design decision*

**Model answer**

Day 1: rate yourself in the five areas with one real question each, recorded. Choose the two weakest for 60% of the time. Week 1: repair gaps in the weakest area with the question banks and write project evidence. Week 2: daily 30 minutes of coding aloud, two system design scenarios, first mock interview. Week 3: theory in one-minute answers, three behavioural stories, second mock interview with a stranger. Week 4: repeat failures only, polish projects, sleep. Checkpoints: coding tasks solved in 25 minutes with tests in at least 4 of 5 cases, design score of 21 of 28, 80% of the question bank rated confident, both project scripts within time. Leave out rare algorithms, tools that are not in the job description, and new projects. If two checkpoints are missed, reduce the scope instead of the sleep.

**Explanation**

The plan is an optimisation problem: spend time where the expected gain is highest and measure progress by performance instead of hours.
