# Validation answers — Module 02: Mathematics for Machine Learning

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Notation and numerical thinking

### Reading mathematical notation

1. *Explain:* Translate "y-hat equals the sum over i of w_i times x_i, plus b" into code.

   **Expected:** `y_hat = sum(w[i] * x[i] for i in range(len(x))) + b`, or `w @ x + b` in NumPy.

2. *Do:* For scores [0.1, 0.7, 0.2], give max and argmax.

   **Expected:** max is 0.7 (the value); argmax is 1 (the index).

### Logarithms, exponents and numerical stability

1. *Explain:* Why do libraries sum log-probabilities instead of multiplying probabilities?

   **Expected:** A product of many values below 1 underflows to zero in floating point. Sums of logs stay in a representable range and preserve ordering.

2. *Do:* Multiply 0.1 by itself 400 times in floats, then compute the sum of 400 logs of 0.1.

   **Expected:** The product prints 0.0. The log-sum is about -921.03.

## 2. Vectors and geometry

### Vector operations

1. *Explain:* What does a dot product of zero, a large positive value and a negative value mean geometrically?

   **Expected:** Zero means perpendicular. Positive means pointing in broadly the same direction, scaled by the lengths. Negative means an angle greater than 90 degrees.

2. *Do:* Compute the dot product and cosine of [3, 4] and [4, 3].

   **Expected:** Dot product 24; both norms are 5, so cosine is 24/25 = 0.96.

### Norms and distances

1. *Explain:* When do cosine similarity and dot product give the same ranking?

   **Expected:** When all vectors are normalised to unit length. Otherwise the dot product also rewards larger magnitude.

2. *Do:* Normalise [3, 4] and verify its length.

   **Expected:** [0.6, 0.8]; its norm is 1.

### Vector spaces

1. *Explain:* What does it mean for two features to be linearly dependent, and why does it matter?

   **Expected:** One can be written as a multiple or combination of the others, so it adds no new information. In linear regression it makes the coefficients unstable or undefined.

2. *Do:* Are [1, 2] and [2, 4] independent? What do they span?

   **Expected:** No; the second is twice the first. They span a line, not the plane.

## 3. Matrices and linear transformations

### Matrix operations

1. *Explain:* A batch has shape (32, 128) and a layer has weights of shape (128, 64). What is the output shape and what does each number mean?

   **Expected:** (32, 64): 32 examples, each now described by 64 features. The inner 128s must match and disappear.

2. *Do:* Multiply [[1, 2], [3, 4]] by [[0, 1], [1, 0]] and then swap the order.

   **Expected:** A·B is [[2, 1], [4, 3]] (columns swapped); B·A is [[3, 4], [1, 2]] (rows swapped). Order matters.

### Inverse, rank and linear systems

1. *Explain:* Why is `np.linalg.solve(A, b)` preferred over `np.linalg.inv(A) @ b`?

   **Expected:** It is faster and numerically more accurate, because it never forms the inverse explicitly.

2. *Do:* Is [[2, 4], [1, 2]] invertible?

   **Expected:** No. Its determinant is 2·2 − 4·1 = 0, so it is singular and its rank is 1.

### Decompositions

1. *Explain:* What is an eigenvector of a matrix, in one sentence?

   **Expected:** A direction that the transformation only stretches or shrinks by a factor, the eigenvalue, without rotating it off its line.

2. *Do:* Find the eigenvalues of [[2, 0], [0, 3]] and state the eigenvectors.

   **Expected:** 2 and 3, with eigenvectors along [1, 0] and [0, 1].

3. *Apply:* A 1000×1000 matrix is approximated by rank 8. How many numbers are stored before and after?

   **Expected:** 1,000,000 before. Two factors of 1000×8 give 16,000 after, which is the same saving LoRA exploits.

## 4. Descriptive statistics

### Centre and spread

1. *Explain:* Average latency is 120 ms but p99 is 4 s. Why is the mean misleading here?

   **Expected:** The distribution has a long tail. The mean hides the one request in a hundred that is extremely slow; report median and high percentiles.

2. *Do:* Compute mean, median and sample standard deviation of [2, 4, 4, 10].

   **Expected:** Mean 5, median 4, sample variance (9+1+1+25)/3 = 12, standard deviation about 3.46.

### Relationships between variables

1. *Explain:* Pearson correlation between x and y is zero. Are they unrelated?

   **Expected:** Not necessarily. Pearson measures linear association only; y = x² on symmetric x has zero correlation and perfect dependence.

2. *Do:* Two variables have covariance 12 and standard deviations 4 and 6. What is the correlation?

   **Expected:** 12 / (4 × 6) = 0.5.

## 5. Probability

### Probability foundations

1. *Explain:* What is the difference between P(A|B) and P(B|A)?

   **Expected:** They condition on different events and are generally unequal. P(positive test | disease) can be 99% while P(disease | positive test) is only 9% when the disease is rare.

2. *Do:* A fraud detector catches 90% of fraud and flags 5% of normal transactions. 1% of transactions are fraud. What is P(fraud | flagged)?

   **Expected:** 0.9×0.01 / (0.9×0.01 + 0.05×0.99) = 0.009 / 0.0585 ≈ 15.4%.

### Random variables and expectation

1. *Explain:* Can a probability density be greater than 1?

   **Expected:** Yes. Density is not probability; only the area under the curve over an interval is, and total area must equal 1.

2. *Do:* A retry succeeds with probability 0.8 each time. What is the expected number of attempts until success?

   **Expected:** 1 / 0.8 = 1.25 (geometric distribution).

### Probability distributions

1. *Explain:* State the central limit theorem and one practical consequence.

   **Expected:** The distribution of sample means approaches a normal distribution as sample size grows, whatever the original shape (with finite variance). This justifies error bars around averaged metrics.

2. *Do:* Simulate 10,000 means of 50 uniform samples and compare the spread with theory.

   **Expected:** Standard deviation of the means is close to 0.2887 / √50 ≈ 0.0408.

## 6. Inferential statistics

### Sampling and confidence intervals

1. *Explain:* What does a 95% confidence interval mean?

   **Expected:** If the sampling procedure were repeated many times, about 95% of the intervals built this way would contain the true value. It is not a 95% probability about this one interval.

2. *Do:* A model is right on 80 of 100 cases. Give an approximate 95% interval for its accuracy.

   **Expected:** 0.8 ± 1.96×√(0.8×0.2/100) = 0.8 ± 0.078, so roughly 72% to 88%.

### Hypothesis testing

1. *Explain:* A p-value is 0.03. What does it mean, and what does it not mean?

   **Expected:** If there were no real difference, a result at least this extreme would occur about 3% of the time. It is not the probability that the null hypothesis is true, nor the size of the effect.

2. *Apply:* You try 20 prompt variants against a baseline and one reaches p < 0.05. Do you ship it?

   **Expected:** Not on that evidence. With 20 tests, about one false positive is expected. Correct for multiple comparisons or confirm on a fresh held-out set.

## 7. Calculus for learning

### Derivatives

1. *Explain:* What does it mean that the derivative of a loss with respect to a weight is −4?

   **Expected:** Increasing the weight slightly decreases the loss at about 4 units per unit of weight, so gradient descent will increase that weight.

2. *Do:* Differentiate f(x) = 3x² + 2x and evaluate at x = 2. Check with a finite difference.

   **Expected:** f'(x) = 6x + 2 = 14. (f(2.001) − f(1.999)) / 0.002 ≈ 14.

### Gradients and the chain rule

1. *Explain:* Why does a network with many layers depend on the chain rule?

   **Expected:** The loss is a composition of layer functions. The chain rule multiplies local derivatives backward, giving each weight its effect on the final loss.

2. *Do:* For L = (w·x − y)² with w = 2, x = 3, y = 5, compute dL/dw.

   **Expected:** 2·(wx − y)·x = 2·(6 − 5)·3 = 6.

## 8. Optimisation

### Gradient descent

1. *Explain:* Loss goes 1.0, 3.2, 11, 45. What is the most likely cause?

   **Expected:** The learning rate is too large, so each step overshoots the minimum and lands further away. Reduce it, typically by a factor of 3 to 10.

2. *Do:* Run three steps of gradient descent on f(w) = w² from w = 4 with learning rate 0.25.

   **Expected:** The gradient is 2w, so w becomes 2, 1, 0.5.

### Beyond plain descent

1. *Explain:* How is minimising mean squared error related to maximum likelihood?

   **Expected:** If errors are assumed normally distributed with constant variance, maximising the likelihood of the data is equivalent to minimising squared error.

2. *Do:* Compare plain descent and momentum 0.9 on an elongated quadratic, counting steps to reach a loss below 0.001.

   **Expected:** With a suitable learning rate, momentum needs clearly fewer steps because it damps oscillation across the narrow direction.

## 9. Information theory

### Entropy and cross-entropy

1. *Explain:* Why is cross-entropy loss only −log(p) of the correct class when labels are one-hot?

   **Expected:** All other terms are multiplied by a zero label. Only the probability assigned to the true class remains.

2. *Do:* A model gives the correct token probability 0.25. What are the loss in nats and the perplexity of that single prediction?

   **Expected:** −ln(0.25) ≈ 1.386 nats; perplexity e^1.386 = 4, as if choosing uniformly among four options.
