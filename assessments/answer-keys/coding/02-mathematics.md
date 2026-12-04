# Solutions — Module 02: Mathematics for Machine Learning

## 1. Cosine similarity and top-k

*Coding challenge*

**Reference solution**

```python
import math


def cosine(a, b):
    if len(a) != len(b):
        raise ValueError(f"length mismatch: {len(a)} vs {len(b)}")
    dot = sum(x * y for x, y in zip(a, b))
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return dot / norm if norm else 0.0


def top_k(query, vectors, k):
    scored = [(i, round(cosine(query, v), 4)) for i, v in enumerate(vectors)]
    scored.sort(key=lambda pair: (-pair[1], pair[0]))
    return scored[:k]
```

**Explanation**

Cosine is the dot product divided by both lengths. The sort key negates the score so that one ascending sort gives highest first with the lowest index breaking ties. This is an exact nearest-neighbour search, the baseline that every vector index is measured against.

## 2. Bayes by formula and by simulation

*Coding challenge*

**Reference solution**

```python
import random


def posterior(prior, sensitivity, false_positive_rate):
    true_positive = prior * sensitivity
    false_positive = (1 - prior) * false_positive_rate
    evidence = true_positive + false_positive
    return true_positive / evidence if evidence else 0.0


def simulate(prior, sensitivity, false_positive_rate, n, seed=0):
    rng = random.Random(seed)
    positives = true_positives = 0
    for _ in range(n):
        has_condition = rng.random() < prior
        rate = sensitivity if has_condition else false_positive_rate
        if rng.random() < rate:
            positives += 1
            true_positives += has_condition
    return true_positives / positives if positives else 0.0
```

**Explanation**

The denominator is the law of total probability: positives from people with the condition plus positives from people without it. The table in the demo shows the posterior moving from 2% to 95% with the same test, which is why precision must be reported at the real base rate.

## 3. Gradient descent with a numerical check

*Coding challenge*

**Reference solution**

```python
def loss(w, b, xs, ys):
    return sum((w * x + b - y) ** 2 for x, y in zip(xs, ys)) / len(xs)


def gradients(w, b, xs, ys):
    n = len(xs)
    errors = [w * x + b - y for x, y in zip(xs, ys)]
    return (2 / n * sum(e * x for e, x in zip(errors, xs)), 2 / n * sum(errors))


def numeric_gradients(w, b, xs, ys, eps=1e-5):
    dw = (loss(w + eps, b, xs, ys) - loss(w - eps, b, xs, ys)) / (2 * eps)
    db = (loss(w, b + eps, xs, ys) - loss(w, b - eps, xs, ys)) / (2 * eps)
    return dw, db


def fit(xs, ys, lr=0.05, steps=2000):
    w = b = 0.0
    for _ in range(steps):
        dw, db = gradients(w, b, xs, ys)
        w -= lr * dw
        b -= lr * db
    return w, b
```

**Explanation**

Both gradients come from the chain rule: the derivative of the square times the derivative of the prediction (x for w, 1 for b). The central difference has much lower error than a one-sided difference. Use this check for any custom loss you write later.

## 4. Softmax temperature and cross-entropy

*Output prediction*

**Output**

```text
0.5 [0.867, 0.117, 0.016] entropy 0.441
1.0 [0.665, 0.245, 0.09] entropy 0.832
5.0 [0.402, 0.329, 0.269] entropy 1.085
[0.408, 1.408, 2.408]
4.0
```

**Explanation**

Low temperature concentrates probability on the highest score and lowers entropy; high temperature flattens it. The cross-entropy loss for each possible true class is −log(p), so the least likely class costs the most. The last line shows that perplexity undoes the logarithm: a probability of 0.25 behaves like a choice among four equal options. Subtracting the maximum before exponentiating avoids overflow without changing the result.

## 5. The confidence interval that was too narrow

*Debugging exercise*

**Reference solution**

```python
import random


def diff_interval(a, b, rounds=4000, seed=0):
    """a and b are lists of 0/1 correctness for the same examples."""
    if len(a) != len(b):
        raise ValueError("paired comparison needs equal lengths")
    rng = random.Random(seed)
    n = len(a)
    per_example = [y - x for x, y in zip(a, b)]
    diffs = sorted(sum(rng.choices(per_example, k=n)) / n for _ in range(rounds))
    return diffs[int(0.025 * rounds)], diffs[int(0.975 * rounds) - 1]


if __name__ == "__main__":
    rng = random.Random(3)
    a = [1] * 78 + [0] * 22
    b = [1] * 80 + [0] * 20
    rng.shuffle(b)
    low, high = diff_interval(a, b)
    print(f"difference 0.02, 95% interval [{low:.2f}, {high:.2f}]")
```

**Output of the corrected program**

```text
difference 0.02, 95% interval [-0.08, 0.13]
```

**Explanation**

1. Resampling `n * 10` items pretends you have ten times more data, which shrinks the interval by about √10. 2. The models were scored on the same examples, so resampling them independently throws away the pairing; resample the per-example difference instead. 3. Twenty rounds with the minimum and maximum is neither stable nor a 95% interval; use thousands of rounds and the 2.5 and 97.5 percentiles. A seed makes the report reproducible.

## 6. Visualise gradient descent

*Implementation task*

**Model answer**

The gradient is (2x, 20y). The y-update multiplies y by (1 − 20·lr) each step: 0.8 at 0.01, 0 at 0.05, −0.8 at 0.09 and −1.2 at 0.11. A factor with absolute value above 1 diverges, and a negative factor changes sign every step, which is the zigzag. The x-update factor is (1 − 2·lr), always close to 1, so x is the slow direction. Rescaling y so both directions have equal curvature removes the conflict, which is what feature standardisation does.

**Explanation**

The steepest direction limits the learning rate while the flattest direction determines the number of steps. This single picture explains feature scaling, momentum and adaptive optimisers.

## 7. Is the new prompt better?

*Scenario*

**Model answer**

The observed gain is 6 points (74% to 80%). In a paired design only the 33 disagreements matter: 21 against 12. If the prompts were equally good, each disagreement would be a fair coin. The chance of a split at least this uneven in either direction is about 0.16 (exact binomial, two-sided), so the evidence is suggestive, not conclusive. A paired bootstrap interval for the gain is roughly −1 to +13 points. Recommendation: do not claim a 6-point improvement. If B has no extra cost or risk, release it behind an A/B split or collect another 200–300 questions first. Also inspect the 12 cases that got worse: one severe regression can matter more than nine small wins. Repeat each generation several times, because a single sample per question mixes prompt quality with sampling noise.

**Explanation**

Significance and decision are different questions. Weak evidence can still justify a cheap, reversible change, and strong evidence may not justify a risky one.

## 8. Choosing a similarity measure

*Design decision*

**Model answer**

(a) Vectors are unit length, so cosine, dot product and Euclidean distance give the same ranking; choose dot product because it is cheapest, and record the assumption in a test that checks the norms. (b) Length encodes popularity. Dot product favours popular items, which often improves click-through but reduces discovery; cosine removes popularity and surfaces niche items that match taste. Choose by product goal and measure both offline and online. A common compromise is cosine for retrieving candidates, with popularity added as an explicit feature in a later ranking step, so the trade-off is visible and tunable.

**Explanation**

The measure is a modelling decision about whether magnitude carries meaning. Making that decision explicit avoids accidental popularity bias.
