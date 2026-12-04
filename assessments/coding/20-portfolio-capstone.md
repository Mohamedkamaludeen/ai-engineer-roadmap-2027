# Practical tasks — Module 20: Portfolio and Capstone

Solutions and explanations: `assessments/answer-keys/coding/20-portfolio-capstone.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Repository readiness checker

*Coding challenge · Beginner · Portfolio strategy*

Folder: `assessments/coding/exercises/20-portfolio-capstone/p01_repository_readiness/`

**Problem**

Write `check_repo(files)`, where `files` maps a path to its text content. Return a dictionary `{"score": int, "issues": [...]}`. Checks, each worth 10 points: `README.md` exists; README contains the headings `## Quick start`, `## Results` and `## Limitations` (10 points each); at least one file `tests/test_*.py`; a workflow in `.github/workflows/`; a `LICENSE`; a dependency file (`pyproject.toml` or `requirements.txt`); an `evaluation/` folder with at least one file; no secret found. A secret is text that matches `(api[_-]?key|token|password)\s*[:=]\s*['"][A-Za-z0-9_\-]{16,}['"]`, ignoring case. Issues are messages in this order: `"missing README.md"`, `"README lacks <heading>"`, `"no tests"`, `"no CI workflow"`, `"no license"`, `"no dependency file"`, `"no evaluation"`, `"possible secret in <path>"` (for each file, sorted).

**Input**

A dictionary of strings.

**Constraints**

- Headings must match a complete line, ignoring case and spaces at the end
- If the README is missing, report only "missing README.md" and no heading issues

**Starter code**

```python
import re


def check_repo(files):
    raise NotImplementedError
```

**Demo program**

```python
repository = {
    "README.md": "# Policy assistant\n## Quick start\nmake run\n## Results\n86% correct on 150 questions",
    "requirements.txt": "fastapi", "tests/unit/test_chunks.py": "", "settings.py": 'password = "SuperSecretValue123"',
}
report = check_repo(repository)
print("score:", report["score"])
for issue in report["issues"]:
    print("-", issue)
```

**Expected output of the demo**

```text
score: 50
- README lacks ## Limitations
- no CI workflow
- no license
- no evaluation
- possible secret in settings.py
```

**Edge cases**

- Missing README
- Placeholder values that are not secrets
- Tests in subfolders

**Validation criteria**

- [ ] All tests pass
- [ ] All your flagship repositories reach at least 90

## 2. Load test summary

*Coding challenge · Intermediate · Production projects*

Folder: `assessments/coding/exercises/20-portfolio-capstone/p02_load_test_summary/`

**Problem**

Write `summarise(samples)`, where `samples` is a list of `(load_rps, latency_s, ok)`. Return a list of rows sorted by load: `{"rps", "n", "p50", "p95", "error_rate"}` with percentiles of successful requests by the nearest-rank method (index `ceil(q × n) − 1`), rounded to 2 decimals, None if there are no successes, and the error rate rounded to 3 decimals. Write `max_load(rows, p95_limit, error_limit)`, which returns the highest load such that this load and all smaller loads meet both limits, or None.

**Input**

A list of tuples; limits.

**Constraints**

- The limit values themselves are acceptable
- A load without successful requests never meets the limit

**Starter code**

```python
import math


def summarise(samples):
    raise NotImplementedError


def max_load(rows, p95_limit, error_limit):
    raise NotImplementedError
```

**Demo program**

```python
import random
rng = random.Random(4)
samples = []
for load, base in [(5, 1.1), (10, 1.2), (20, 1.6), (30, 6.0)]:
    for _ in range(200):
        samples.append((load, base * rng.uniform(0.8, 1.6), rng.random() > (0.0 if load < 30 else 0.08)))
rows = summarise(samples)
for row in rows:
    print(row)
print("supported load for p95 <= 3 s and errors <= 1%:", max_load(rows, 3.0, 0.01))
```

**Expected output of the demo**

```text
{'rps': 5, 'n': 200, 'p50': 1.33, 'p95': 1.73, 'error_rate': 0.0}
{'rps': 10, 'n': 200, 'p50': 1.42, 'p95': 1.9, 'error_rate': 0.0}
{'rps': 20, 'n': 200, 'p50': 1.94, 'p95': 2.46, 'error_rate': 0.0}
{'rps': 30, 'n': 200, 'p50': 7.16, 'p95': 9.39, 'error_rate': 0.03}
supported load for p95 <= 3 s and errors <= 1%: 20
```

**Edge cases**

- Load level where everything fails
- Better values at a higher load after a violation

**Validation criteria**

- [ ] All tests pass
- [ ] A table like this is in the README of your production project

## 3. Project score from a rubric

*Coding challenge · Intermediate · Language projects*

Folder: `assessments/coding/exercises/20-portfolio-capstone/p03_project_score/`

**Problem**

Write `grade(rubric, scores)`. `rubric` is a list of `{"name", "weight", "minimum"}`; `scores` maps names to 0–4. The result is the weighted average as a percentage (4 = 100%), rounded to 1 decimal. Return `{"percent", "passed", "reasons"}`. A project passes with at least 70% and if each criterion reaches its minimum. Reasons: `"missing score: <name>"`, `"<name> below minimum (<score> < <minimum>)"` in rubric order, then `"total below 70%"`. Missing scores count as 0. Raise `ValueError` for scores outside 0–4 or if the weights do not sum to 100.

**Input**

A list of dictionaries and a dictionary.

**Constraints**

- A missing score creates only the "missing" reason, not the "below minimum" reason

**Starter code**

```python
def grade(rubric, scores):
    raise NotImplementedError
```

**Demo program**

```python
rubric = [
    {"name": "works as specified", "weight": 30, "minimum": 3}, {"name": "evaluation", "weight": 25, "minimum": 2},
    {"name": "security", "weight": 20, "minimum": 2}, {"name": "operations", "weight": 15, "minimum": 1},
    {"name": "documentation", "weight": 10, "minimum": 1},
]
print(grade(rubric, {"works as specified": 4, "evaluation": 3, "security": 3, "operations": 2, "documentation": 3}))
print(grade(rubric, {"works as specified": 4, "evaluation": 4, "security": 1, "operations": 4, "documentation": 4}))
```

**Expected output of the demo**

```text
{'percent': 78.8, 'passed': True, 'reasons': []}
{'percent': 85.0, 'passed': False, 'reasons': ['security below minimum (1 < 2)']}
```

**Edge cases**

- High total with one unacceptable criterion
- Missing scores

**Validation criteria**

- [ ] All tests pass
- [ ] You graded one of your own projects and wrote a reason for each score

## 4. Money and rounding

*Output prediction · Beginner · Foundation projects*

Folder: `assessments/coding/exercises/20-portfolio-capstone/p04_money_and_rounding/`

**Problem**

Project 01 demands exact totals. Predict which lines show surprising results.

**Program**

```python
from decimal import ROUND_HALF_UP, Decimal

print(sum([0.1] * 3) == 0.3, sum([Decimal("0.1")] * 3) == Decimal("0.3"))
print(round(2.675, 2), round(Decimal("2.675"), 2))
print(Decimal(0.1) == Decimal("0.1"))
amounts = [Decimal("10.005"), Decimal("10.005")]
cent = Decimal("0.01")
per_line = sum(a.quantize(cent, ROUND_HALF_UP) for a in amounts)
at_end = sum(amounts).quantize(cent, ROUND_HALF_UP)
print(per_line, at_end)
print(round(0.5), round(1.5), round(2.5))
```

**Validation criteria**

- [ ] You predicted the difference between per-line and final rounding
- [ ] Your Project 01 uses Decimal from strings

## 5. The README that promises too much

*Debugging exercise · Intermediate · Language projects*

Folder: `assessments/coding/exercises/20-portfolio-capstone/p05_the_readme/`

**Problem**

Review this README excerpt as a critical interviewer. The numbers come from the project's own evaluation file: 60 questions generated by a model from the indexed documents, 57 answered correctly, 3 wrong, no unanswerable questions, tested once. Find the misleading statements and write a correct version.

**Program**

```python
readme = """
Our AI assistant answers with 95% accuracy and never hallucinates.
It is production-ready and scales to millions of users.
It is 10x faster than humans and fully secure.
"""
print(readme)
```

**Validation criteria**

- [ ] All unsupported claims found
- [ ] Interval or sample size stated
- [ ] Limitations section written without excuses

## 6. Capstone operation diary

*Implementation task · Advanced · The capstone*

**Problem**

Operate your capstone for four weeks with at least five real users. Write a weekly entry with usage, quality sample, latency, cost, incidents, changes, and one decision. At the end, write the final report.

**Expected result**

Four entries with numbers, at least one incident or near miss with prevention, one safe change of model, prompt or index with before and after values, and a final report of two to three pages.

**Validation criteria**

- [ ] Weekly numbers with a consistent method
- [ ] At least one change through the gate
- [ ] Incident or drill documented
- [ ] Honest final recommendation

## 7. Architecture defence

*Scenario · Advanced · The capstone*

**Problem**

An experienced engineer reviews your capstone for 30 minutes with these questions: 1. Show me what happens if two users ask the same question with different permissions. 2. What is the most expensive request? 3. Which failure would you notice last? 4. Why is this an agent? 5. How would you delete one person's data? 6. Which test are you missing? 7. What would you cut to halve the cost? 8. How do you know the judge is right? Prepare answers.

**Expected result**

For each question a short direct answer, evidence from code, logs or reports, and an honest gap if there is one.

**Validation criteria**

- [ ] Eight answers with evidence
- [ ] At least two gaps admitted with a plan
- [ ] No answer longer than two minutes before the first follow-up

## 8. Portfolio plan

*Design decision · Intermediate · Portfolio strategy*

**Problem**

Design your portfolio: three flagship projects and up to five small ones from the project library, matched to one target role. For each flagship, write the claim, evidence, special difficulty, and how it differs from the others. Decide the order and what you leave out.

**Expected result**

One page with target role, claims, skill coverage matrix, order of work, definition of done and stop rules.

**Validation criteria**

- [ ] Claims are different and testable
- [ ] Coverage matrix complete
- [ ] Definition of done and stop rule
- [ ] Something deliberately left out
