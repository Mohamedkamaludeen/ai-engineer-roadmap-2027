# Practical tasks — Module 13: AI Evaluation and Quality Engineering

Solutions and explanations: `assessments/answer-keys/coding/13-ai-evaluation.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Text metrics: normalised match and token F1

*Coding challenge · Beginner · Metrics*

Folder: `assessments/coding/exercises/13-ai-evaluation/p01_text_metrics/`

**Problem**

Write `normalise(text)` (lower-case, remove punctuation, remove the articles a, an, the, collapse spaces), `exact_match(prediction, references)` returning 1.0 or 0.0, `token_f1(prediction, references)` returning the best F1 over all references rounded to 4 decimals, and `numeric_match(prediction, expected, tolerance)` that finds the first number in the prediction (thousands separators `,` allowed) and compares it.

**Input**

Strings, a list of reference strings, numbers.

**Constraints**

- Token F1 counts repeated tokens correctly (multiset overlap)
- If both texts are empty after normalisation, F1 is 1.0; if only one is empty, 0.0
- `numeric_match` returns False if there is no number

**Starter code**

```python
def normalise(text):
    raise NotImplementedError


def exact_match(prediction, references):
    raise NotImplementedError


def token_f1(prediction, references):
    raise NotImplementedError


def numeric_match(prediction, expected, tolerance=0.01):
    raise NotImplementedError
```

**Demo program**

```python
pairs = [("The limit is 50 MB", "The limit is 20 MB"), ("30 days", "thirty days"), ("Paris, France", "paris france")]
for prediction, reference in pairs:
    print(f"{prediction!r:22} {reference!r:22} exact={exact_match(prediction, [reference])} f1={token_f1(prediction, [reference])}")
```

**Expected output of the demo**

```text
'The limit is 50 MB'   'The limit is 20 MB'   exact=0.0 f1=0.75
'30 days'              'thirty days'          exact=0.0 f1=0.5
'Paris, France'        'paris france'         exact=1.0 f1=1.0
```

**Edge cases**

- Empty prediction
- Repeated words
- Number with thousands separators

**Validation criteria**

- [ ] All tests pass
- [ ] You can name a case in which each metric misleads

## 2. Calibrating a judge

*Coding challenge · Intermediate · Human and model judges*

Folder: `assessments/coding/exercises/13-ai-evaluation/p02_calibrating_a_judge/`

**Problem**

Write `judge_report(human, judge)` for lists of booleans (True = output is good). Return `agreement`, `kappa`, `tpr` (share of good outputs that the judge calls good), `tnr` (share of bad outputs that the judge calls bad), all rounded to 3 decimals, or None for a rate with no cases. Then write `corrected_pass_rate(observed, tpr, tnr)`, which estimates the true pass rate from the judge's observed pass rate with `(observed + tnr − 1) / (tpr + tnr − 1)`, limited to 0–1. Return None if `tpr + tnr <= 1`.

**Input**

Two equal-length lists; three floats.

**Constraints**

- Kappa is 1.0 if chance agreement is 1 and both agree completely
- Raise `ValueError` for empty or unequal lists

**Starter code**

```python
def judge_report(human, judge):
    raise NotImplementedError


def corrected_pass_rate(observed, tpr, tnr):
    raise NotImplementedError
```

**Demo program**

```python
human = [True] * 80 + [False] * 20
lenient = [True] * 80 + [True] * 13 + [False] * 7
report = judge_report(human, lenient)
print(report)
observed = sum(lenient) / len(lenient)
print("observed pass rate:", observed, "| corrected:", round(corrected_pass_rate(observed, report["tpr"], report["tnr"]), 3))
```

**Expected output of the demo**

```text
{'agreement': 0.87, 'kappa': 0.463, 'tpr': 1.0, 'tnr': 0.35}
observed pass rate: 0.93 | corrected: 0.8
```

**Edge cases**

- No bad outputs in the sample
- Judge no better than chance
- Correction outside 0–1

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain why tnr matters more than agreement for finding failures

## 3. A release gate

*Coding challenge · Advanced · Comparing and gating*

Folder: `assessments/coding/exercises/13-ai-evaluation/p03_a_release_gate/`

**Problem**

Write `gate(baseline, candidate, rules)`. Both inputs map a case id to `{"passes": list of bool (repeated runs), "slice": str, "critical": bool, "latency": float}`. Rules: `max_drop` (overall), `max_slice_drop`, `min_slice_n`, `max_latency_increase` (relative, on the mean). A case's score is the mean of its runs. Return `{"ok", "reasons", "overall": (baseline, candidate), "worse", "better"}`. Reasons in order: `"missing cases: ..."`, `"critical case <id> at <rate>"` for each critical case with a score below 1, `"overall dropped by <x>"`, `"slice <name> dropped by <x>"`, `"latency up <x>%"`. Compare only common cases. `worse` and `better` are sorted lists of ids whose score changed.

**Input**

Two result dictionaries and a rules dictionary.

**Constraints**

- Drops are in points with 3 decimals, latency in whole percent
- Slices smaller than `min_slice_n` are not checked
- Use a tolerance of 1e-9 for comparisons

**Starter code**

```python
def gate(baseline, candidate, rules):
    raise NotImplementedError
```

**Demo program**

```python
rules = {"max_drop": 0.02, "max_slice_drop": 0.10, "min_slice_n": 3, "max_latency_increase": 0.10}
row = lambda p, s, c=False, l=2.0: {"passes": [bool(x) for x in p], "slice": s, "critical": c, "latency": l}
old = {"faq-1": row([1, 1, 1], "faq"), "faq-2": row([0, 0, 1], "faq"), "faq-3": row([0, 1, 0], "faq"),
       "ref-1": row([1, 1, 1], "refund", True), "ref-2": row([1, 1, 1], "refund"), "ref-3": row([1, 1, 1], "refund")}
new = {"faq-1": row([1, 1, 1], "faq"), "faq-2": row([1, 1, 1], "faq"), "faq-3": row([1, 1, 1], "faq"),
       "ref-1": row([1, 0, 1], "refund", True), "ref-2": row([1, 1, 0], "refund"), "ref-3": row([1, 1, 1], "refund")}
result = gate(old, new, rules)
print("ok:", result["ok"], "overall:", result["overall"])
for reason in result["reasons"]:
    print(" -", reason)
print("worse:", result["worse"], "better:", result["better"])
```

**Expected output of the demo**

```text
ok: False overall: (0.778, 0.889)
 - critical case ref-1 at 0.67
 - slice refund dropped by 0.222
worse: ['ref-1', 'ref-2'] better: ['faq-2', 'faq-3']
```

**Edge cases**

- Candidate lacks cases
- Average improves while a slice gets worse
- Very small slices

**Validation criteria**

- [ ] All tests pass
- [ ] You can justify each threshold for a product of your own

## 4. How precise is a pass rate?

*Output prediction · Intermediate · Comparing and gating*

Folder: `assessments/coding/exercises/13-ai-evaluation/p04_how_precise_is/`

**Problem**

Estimate the width of each interval and the result of the paired example before running.

**Program**

```python
import math


def interval(p, n):
    half = 1.96 * math.sqrt(p * (1 - p) / n)
    return round(p - half, 3), round(p + half, 3)


for n in (50, 200, 800):
    print(n, interval(0.85, n))

a = [1] * 85 + [0] * 15
b = [1] * 85 + [0] * 10 + [1] * 5
wins = sum(y > x for x, y in zip(a, b))
losses = sum(x > y for x, y in zip(a, b))
print("A", sum(a) / 100, "B", sum(b) / 100, "| B wins", wins, "loses", losses)
print("chance of 5:0 or 0:5 by luck:", 2 * 0.5**5)
print("repetitions needed to halve the interval:", (2) ** 2, "times the data")
```

**Validation criteria**

- [ ] You estimated the interval for n = 50 within 3 points
- [ ] You can explain the advantage of pairing

## 5. The judge that loves everything

*Debugging exercise · Intermediate · Human and model judges*

Folder: `assessments/coding/exercises/13-ai-evaluation/p05_the_judge_that_loves/`

**Problem**

This comparison reports that the new prompt wins 100% of the time. The judge is a simple stand-in with a typical bias. Fix the evaluation procedure, not the judge.

**Program**

```python
def biased_judge(first, second):
    """Stand-in for an LLM judge that prefers the first answer unless the second is clearly better."""
    return "first" if first["quality"] >= second["quality"] - 1 else "second"


def compare(pairs, judge):
    wins = 0
    for new, old in pairs:
        if judge(new, old) == "first":
            wins += 1
    return wins / len(pairs)


if __name__ == "__main__":
    pairs = [({"quality": 5}, {"quality": 5}), ({"quality": 4}, {"quality": 5}), ({"quality": 7}, {"quality": 5})]
    print(compare(pairs, biased_judge))
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can name two other judge biases and how to control them

## 6. From production trace to regression case

*Implementation task · Intermediate · Continuous evaluation*

**Problem**

Design and implement a small process: a JSON Lines file with traces (input, output, versions, feedback), a command that shows uncertain or negatively rated traces for review, a label step (pass or fail with a reason), removal of personal data, and an export to the evaluation set with a stable id and a link to the trace.

**Expected result**

Running the process on 20 sample traces creates at least 5 new cases. Each has an input, criteria, slice, origin and reviewer. Duplicates are not added again.

**Validation criteria**

- [ ] Random sample included
- [ ] Personal data removed before export
- [ ] Criteria written, not copied outputs
- [ ] Duplicates detected

## 7. Green dashboard, unhappy users

*Scenario · Advanced · Continuous evaluation*

**Problem**

A legal research assistant shows: judge pass rate 96%, thumbs up 94%, p95 latency 4 s, errors 0.1%. Two law firms cancel because "it misses important rulings". The evaluation set has 120 questions generated by a model from the indexed rulings; the judge checks whether the answer is "helpful, clear and grounded". Explain the blind spots and rebuild the evaluation.

**Expected result**

An explanation of why each metric missed the problem, and a new design with expert ground truth and recall-oriented metrics.

**Validation criteria**

- [ ] Circularity of the generated set explained
- [ ] Recall of essential items as the main metric
- [ ] Corpus coverage considered
- [ ] Expert involvement planned

## 8. Evaluation plan for a meeting summariser

*Design decision · Intermediate · Thinking in evaluations*

**Problem**

A product summarises meetings into decisions, action items with owner and date, and open questions. Design the evaluation from prototype to production with a limited budget: one domain expert for 10 hours and 500 for model costs.

**Expected result**

Failure types, dataset, metrics by output part, judge usage, gates and online signals within the budget.

**Validation criteria**

- [ ] Structured parts evaluated with code
- [ ] Expert hours allocated
- [ ] Critical errors defined
- [ ] User edits used as signal
