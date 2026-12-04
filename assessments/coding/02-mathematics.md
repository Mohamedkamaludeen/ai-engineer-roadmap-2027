# Practical tasks — Module 02: Mathematics for Machine Learning

Solutions and explanations: `assessments/answer-keys/coding/02-mathematics.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Cosine similarity and top-k

*Coding challenge · Beginner · Vectors and geometry*

Folder: `assessments/coding/exercises/02-mathematics/p01_cosine_similarity/`

**Problem**

Write `cosine(a, b)` and `top_k(query, vectors, k)` in pure Python. `top_k` returns a list of `(index, similarity)` pairs sorted by similarity from high to low, with ties broken by the lower index. Similarities are rounded to 4 decimals in the output of `top_k`. A zero vector has similarity 0.0 with everything.

**Input**

A query list of floats, a list of vectors with the same length, and an integer k.

**Constraints**

- No NumPy
- Raise `ValueError` if two vectors have different lengths
- If k is larger than the number of vectors, return all of them

**Starter code**

```python
def cosine(a, b):
    raise NotImplementedError


def top_k(query, vectors, k):
    raise NotImplementedError
```

**Demo program**

```python
documents = {"cats": [0.9, 0.1, 0.0], "dogs": [0.8, 0.3, 0.1], "finance": [0.0, 0.2, 0.95]}
names = list(documents)
for index, score in top_k([1.0, 0.2, 0.0], list(documents.values()), k=2):
    print(f"{names[index]:8} {score:.4f}")
```

**Expected output of the demo**

```text
cats     0.9962
dogs     0.9803
```

**Edge cases**

- Zero vector
- k greater than the number of vectors
- Equal scores

**Validation criteria**

- [ ] All tests pass
- [ ] You can state the cost of `top_k` in terms of n and d

## 2. Bayes by formula and by simulation

*Coding challenge · Intermediate · Probability*

Folder: `assessments/coding/exercises/02-mathematics/p02_bayes_by_formula/`

**Problem**

Write `posterior(prior, sensitivity, false_positive_rate)` returning P(condition | positive). Then write `simulate(prior, sensitivity, false_positive_rate, n, seed)` that estimates the same value by simulating n people with `random.Random(seed)`.

**Input**

Probabilities between 0 and 1 and an integer n.

**Constraints**

- Return 0.0 from both functions if no positives are possible or observed
- For each simulated person draw the condition first, then the test result

**Starter code**

```python
import random


def posterior(prior, sensitivity, false_positive_rate):
    raise NotImplementedError


def simulate(prior, sensitivity, false_positive_rate, n, seed=0):
    raise NotImplementedError
```

**Demo program**

```python
for prior in (0.001, 0.01, 0.1, 0.5):
    print(f"prior={prior:<6} posterior={posterior(prior, 0.95, 0.05):.3f}")
```

**Expected output of the demo**

```text
prior=0.001  posterior=0.019
prior=0.01   posterior=0.161
prior=0.1    posterior=0.679
prior=0.5    posterior=0.950
```

**Edge cases**

- Prior of 0 or 1
- False positive rate of 0

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain the demo table to someone without using the word "Bayes"

## 3. Gradient descent with a numerical check

*Coding challenge · Advanced · Optimisation*

Folder: `assessments/coding/exercises/02-mathematics/p03_gradient_descent/`

**Problem**

Fit `y = w·x + b` by minimising mean squared error with gradient descent. Write `gradients(w, b, xs, ys)` (analytic), `numeric_gradients(w, b, xs, ys, eps)` (central differences) and `fit(xs, ys, lr, steps)` returning `(w, b)` starting from zero.

**Input**

Two equal-length lists of floats, a learning rate and a number of steps.

**Constraints**

- Pure Python
- The two gradient functions must agree to 4 decimals

**Starter code**

```python
def loss(w, b, xs, ys):
    return sum((w * x + b - y) ** 2 for x, y in zip(xs, ys)) / len(xs)


def gradients(w, b, xs, ys):
    raise NotImplementedError


def numeric_gradients(w, b, xs, ys, eps=1e-5):
    raise NotImplementedError


def fit(xs, ys, lr=0.05, steps=2000):
    raise NotImplementedError
```

**Demo program**

```python
xs, ys = [0.0, 1.0, 2.0, 3.0], [1.1, 2.9, 5.2, 6.8]
for steps in (1, 10, 100, 2000):
    w, b = fit(xs, ys, steps=steps)
    print(f"steps={steps:<5} w={w:.3f} b={b:.3f} loss={loss(w, b, xs, ys):.4f}")
```

**Expected output of the demo**

```text
steps=1     w=0.842 b=0.400 loss=6.9842
steps=10    w=1.983 b=0.976 loss=0.0253
steps=100   w=1.943 b=1.083 loss=0.0205
steps=2000  w=1.940 b=1.090 loss=0.0205
```

**Edge cases**

- Starting exactly at the solution gives zero gradient
- A learning rate that is too large makes the loss grow

**Validation criteria**

- [ ] All tests pass
- [ ] You can derive both gradients on paper
- [ ] You can explain why learning rate 0.5 diverges here

## 4. Softmax temperature and cross-entropy

*Output prediction · Intermediate · Information theory*

Folder: `assessments/coding/exercises/02-mathematics/p04_softmax_temperature/`

**Problem**

Predict the general pattern first (which row is sharpest, which loss is largest), then estimate the values. Run it and compare.

**Program**

```python
import math


def softmax(scores, temperature=1.0):
    scaled = [s / temperature for s in scores]
    top = max(scaled)
    exps = [math.exp(s - top) for s in scaled]
    return [e / sum(exps) for e in exps]


scores = [2.0, 1.0, 0.0]
for t in (0.5, 1.0, 5.0):
    p = softmax(scores, t)
    entropy = -sum(x * math.log(x) for x in p)
    print(t, [round(x, 3) for x in p], "entropy", round(entropy, 3))

p = softmax(scores)
print([round(-math.log(x), 3) for x in p])
print(round(math.exp(-math.log(0.25)), 2))
```

**Validation criteria**

- [ ] Correct ordering of sharpness and entropy predicted
- [ ] You can explain why subtracting the maximum is safe

## 5. The confidence interval that was too narrow

*Debugging exercise · Intermediate · Inferential statistics*

Folder: `assessments/coding/exercises/02-mathematics/p05_the_confidence/`

**Problem**

This function reports a 95% bootstrap interval for the accuracy difference between two models evaluated on the same examples. It reports "significant" far too often, and the estimate changes wildly between runs. Find the three mistakes.

**Program**

```python
import random


def diff_interval(a, b, rounds=20):
    """a and b are lists of 0/1 correctness for the same examples."""
    diffs = []
    n = len(a)
    for _ in range(rounds):
        sa = random.choices(a, k=n * 10)
        sb = random.choices(b, k=n * 10)
        diffs.append(sum(sb) / len(sb) - sum(sa) / len(sa))
    diffs.sort()
    return diffs[0], diffs[-1]


if __name__ == "__main__":
    a = [1] * 78 + [0] * 22
    b = [1] * 80 + [0] * 20
    print(diff_interval(a, b))
```

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain why pairing usually narrows the interval honestly

## 6. Visualise gradient descent

*Implementation task · Intermediate · Calculus for learning*

**Problem**

Plot the path of gradient descent on `f(x, y) = x² + 10y²` from the point (9, 2) for learning rates 0.01, 0.05, 0.09 and 0.11. Draw contour lines and overlay each path. Under the figure, write two sentences per learning rate.

**Expected result**

Four panels: 0.01 creeps, 0.05 converges directly, 0.09 zigzags across the narrow direction but converges, 0.11 diverges along y.

**Validation criteria**

- [ ] Four labelled panels with equal axis limits
- [ ] Diverging run identified with the numeric reason
- [ ] A sentence connecting the result to feature scaling

## 7. Is the new prompt better?

*Scenario · Advanced · Inferential statistics*

**Problem**

A team ran two prompts on 150 support questions, each question once per prompt. Prompt A was judged correct on 111 and prompt B on 120. The product manager wants to switch today. On 21 questions only B was right and on 12 only A was right. Advise the team with numbers.

**Expected result**

A paired analysis using the disagreements, an honest statement of uncertainty, and a practical recommendation that accounts for risk and cost.

**Validation criteria**

- [ ] Uses the paired disagreements
- [ ] Gives an interval or p-value in the right range
- [ ] Recommends inspecting regressions
- [ ] Separates evidence from decision

## 8. Choosing a similarity measure

*Design decision · Intermediate · Vectors and geometry*

**Problem**

You are building recommendations from two embedding sources: (a) sentence embeddings normalised by the provider, and (b) item vectors from matrix factorisation, whose length grows with item popularity. Choose a similarity measure for each and explain what would go wrong with the alternative.

**Expected result**

A justified choice for each source that mentions vector length and its meaning.

**Validation criteria**

- [ ] Recognises equivalence for unit vectors
- [ ] Explains popularity bias
- [ ] Proposes a way to verify the assumption
