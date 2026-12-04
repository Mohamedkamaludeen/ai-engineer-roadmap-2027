# Solutions — Module 13: AI Evaluation and Quality Engineering

## 1. Text metrics: normalised match and token F1

*Coding challenge*

**Reference solution**

```python
import re
from collections import Counter


def normalise(text):
    text = re.sub(r"[^\w\s]", " ", text.lower())
    return " ".join(w for w in text.split() if w not in {"a", "an", "the"})


def exact_match(prediction, references):
    return float(any(normalise(prediction) == normalise(r) for r in references))


def _f1(prediction, reference):
    p, r = normalise(prediction).split(), normalise(reference).split()
    if not p or not r:
        return float(p == r)
    shared = sum((Counter(p) & Counter(r)).values())
    if not shared:
        return 0.0
    precision, recall = shared / len(p), shared / len(r)
    return 2 * precision * recall / (precision + recall)


def token_f1(prediction, references):
    return round(max(_f1(prediction, r) for r in references), 4)


def numeric_match(prediction, expected, tolerance=0.01):
    match = re.search(r"-?\d[\d,]*(?:\.\d+)?", prediction)
    return bool(match) and abs(float(match.group().replace(",", "")) - expected) <= tolerance
```

**Explanation**

The first demo line shows the danger: a factually wrong answer reaches an F1 of 0.75, while "30 days" and "thirty days" get only 0.5. Overlap metrics measure wording. Use numeric or fact checks when facts matter.

## 2. Calibrating a judge

*Coding challenge*

**Reference solution**

```python
def judge_report(human, judge):
    if not human or len(human) != len(judge):
        raise ValueError("need two equally long, non-empty lists")
    n = len(human)
    agreement = sum(h == j for h, j in zip(human, judge)) / n
    p_h, p_j = sum(human) / n, sum(judge) / n
    chance = p_h * p_j + (1 - p_h) * (1 - p_j)
    kappa = 1.0 if chance == 1 else (agreement - chance) / (1 - chance)
    good = [j for h, j in zip(human, judge) if h]
    bad = [j for h, j in zip(human, judge) if not h]
    return {
        "agreement": round(agreement, 3),
        "kappa": round(kappa, 3),
        "tpr": round(sum(good) / len(good), 3) if good else None,
        "tnr": round(sum(not j for j in bad) / len(bad), 3) if bad else None,
    }


def corrected_pass_rate(observed, tpr, tnr):
    if tpr + tnr <= 1:
        return None
    return min(1.0, max(0.0, (observed + tnr - 1) / (tpr + tnr - 1)))
```

**Explanation**

Agreement of 87% looks good, yet the judge misses 65% of the failures. With known error rates you can correct the observed pass rate, but the better measure is to improve the judge until it recognises failures. Estimate the rates on labels that were not used for writing the judge prompt.

## 3. A release gate

*Coding challenge*

**Reference solution**

```python
def _mean(values):
    values = list(values)
    return sum(values) / len(values) if values else 0.0


def gate(baseline, candidate, rules):
    eps, reasons = 1e-9, []
    missing = sorted(set(baseline) - set(candidate))
    if missing:
        reasons.append(f"missing cases: {', '.join(missing)}")
    common = sorted(set(baseline) & set(candidate))
    old = {i: _mean(baseline[i]["passes"]) for i in common}
    new = {i: _mean(candidate[i]["passes"]) for i in common}
    for i in common:
        if candidate[i]["critical"] and new[i] < 1 - eps:
            reasons.append(f"critical case {i} at {new[i]:.2f}")
    overall = (_mean(old.values()), _mean(new.values()))
    if overall[0] - overall[1] > rules["max_drop"] + eps:
        reasons.append(f"overall dropped by {overall[0] - overall[1]:.3f}")
    for name in sorted({baseline[i]["slice"] for i in common}):
        ids = [i for i in common if baseline[i]["slice"] == name]
        drop = _mean(old[i] for i in ids) - _mean(new[i] for i in ids)
        if len(ids) >= rules["min_slice_n"] and drop > rules["max_slice_drop"] + eps:
            reasons.append(f"slice {name} dropped by {drop:.3f}")
    before = _mean(baseline[i]["latency"] for i in common)
    after = _mean(candidate[i]["latency"] for i in common)
    if before and after / before - 1 > rules["max_latency_increase"] + eps:
        reasons.append(f"latency up {100 * (after / before - 1):.0f}%")
    return {
        "ok": not reasons,
        "reasons": reasons,
        "overall": (round(overall[0], 3), round(overall[1], 3)),
        "worse": [i for i in common if new[i] < old[i] - eps],
        "better": [i for i in common if new[i] > old[i] + eps],
    }
```

**Explanation**

The demo improves the overall score from 0.78 to 0.89 and is still rejected, because a critical refund case became unstable and the slice fell. Missing cases block the release too: otherwise, deleting difficult cases would be the easiest way to improve a score.

## 4. How precise is a pass rate?

*Output prediction*

**Output**

```text
50 (0.751, 0.949)
200 (0.801, 0.899)
800 (0.825, 0.875)
A 0.85 B 0.9 | B wins 5 loses 0
chance of 5:0 or 0:5 by luck: 0.0625
repetitions needed to halve the interval: 4 times the data
```

**Explanation**

With 50 cases, 85% means anything from 75% to 95%. Unpaired intervals for A (85%) and B (90%) overlap strongly, but the paired view shows five changes, all in favour of B, which would happen by luck in about 6% of cases. Halving the width needs four times the data.

## 5. The judge that loves everything

*Debugging exercise*

**Reference solution**

```python
def biased_judge(first, second):
    """Stand-in for an LLM judge that prefers the first answer unless the second is clearly better."""
    return "first" if first["quality"] >= second["quality"] - 1 else "second"


def compare(pairs, judge):
    result = {"win": 0, "loss": 0, "tie": 0}
    for new, old in pairs:
        new_wins_first = judge(new, old) == "first"
        new_wins_second = judge(old, new) == "second"
        if new_wins_first and new_wins_second:
            result["win"] += 1
        elif not new_wins_first and not new_wins_second:
            result["loss"] += 1
        else:
            result["tie"] += 1
    return result


if __name__ == "__main__":
    pairs = [({"quality": 5}, {"quality": 5}), ({"quality": 4}, {"quality": 5}),
             ({"quality": 7}, {"quality": 5}), ({"quality": 2}, {"quality": 6})]
    print(compare(pairs, biased_judge))
```

**Output of the corrected program**

```text
{'win': 1, 'loss': 1, 'tie': 2}
```

**Explanation**

The new answer was always in the first position, so the judge's position bias became the result. Asking in both orders and counting only consistent verdicts removes the effect. The mirror test is a useful property test for any comparison: exchanging the systems must exchange wins and losses.

## 6. From production trace to regression case

*Implementation task*

**Model answer**

Select traces by rule: negative feedback, repeated question within two minutes, failed code checks, plus a random sample so that silent failures are included. Show input, context, output and versions side by side in the terminal. Store label, reason and reviewer separately from the trace. Replace emails, phone numbers and names with neutral tokens and let the reviewer confirm. The id is a hash of the normalised input, which prevents duplicates. Write criteria such as "mentions the 30-day limit" instead of copying the model's answer as the reference. Print a summary by failure type so that the review also feeds prioritisation.

**Explanation**

The connection from real failure to permanent test is what makes quality improve over time. The random sample protects you from seeing only the complaints.

## 7. Green dashboard, unhappy users

*Scenario*

**Model answer**

Blind spots: the generated questions start from documents in the index, so missing rulings can never be noticed. The judge sees only the answer and its context, so an answer can be helpful, clear and grounded while leaving out the decisive ruling. Thumbs up comes from users who do not know what is missing. Latency and errors measure operations only. New design: 1. Lawyers write 100 real research questions with a list of rulings that a competent answer must mention, marked as essential or useful. 2. Main metric: recall of essential rulings, measured at retrieval and in the final answer, by field of law and year. 3. Coverage check of the corpus against an external list of rulings, with freshness alerts. 4. Judge only for single criteria, calibrated with lawyers. 5. Online: sample reviews by experts and tracking of searches that users perform elsewhere afterwards. 6. In the product, show the scope of the search and its limits. Talk to both firms and turn their missing cases into the first regression set.

**Explanation**

All old metrics looked at what was said. The failure was in what was not said, which requires ground truth from outside the system.

## 8. Evaluation plan for a meeting summariser

*Design decision*

**Model answer**

Start with error analysis: the expert reads 20 summaries (3 hours) and names failures, probably missed actions, wrong owner, invented date, and discussion presented as decision. Dataset: 40 transcripts with different length, number of speakers, language and quality; the expert marks action items and decisions (5 hours), which are countable facts. Metrics: precision and recall of action items, owner and date accuracy by code, invented items as a critical error, and decision precision. Open text such as tone has low priority. A judge only matches action items with different wording and is validated on 60 pairs labelled by the expert (2 hours). Gate: no invented owner or date in critical cases, recall not below the previous version by more than 3 points. Model costs: 40 transcripts × 3 runs × a few versions is far below 500. Online: edits by users are the best signal, so store which fields are corrected, and review 20 edited summaries each month. Cases with corrections enter the set after consent.

**Explanation**

Turning a "summary" into countable facts makes most of the evaluation cheap and objective. The expert's hours go where only an expert can decide.
