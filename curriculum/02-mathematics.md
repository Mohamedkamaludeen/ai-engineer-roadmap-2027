# Module 02 — Mathematics for Machine Learning

Build the working mathematics behind models: vectors and matrices, probability, statistics, gradients, optimisation and information theory. Each idea is learned by computing it in NumPy, not by proving it.

**Stage:** Data & ML Engineer · **Milestone:** You can read a model's equations, predict the shape and meaning of every term, and judge whether a metric difference is real.

## Learning objectives

- Read and write the notation used in model documentation and papers
- Predict shapes and interpret dot products, norms and matrix multiplication geometrically
- Apply conditional probability and Bayes' theorem without falling for base-rate errors
- Summarise data, quantify uncertainty and judge whether a difference is statistically meaningful
- Derive gradients with the chain rule and explain why gradient descent converges, stalls or diverges
- Explain cross-entropy and KL divergence, which appear in almost every loss function

## Prerequisites

- Module 01: functions, lists, comprehensions and a working environment
- School algebra: rearranging equations, exponents and logarithms

## What changes for a software engineer

**You can reuse:**

- Algorithmic thinking and complexity analysis apply directly to matrix costs
- Capacity planning and percentile latency have already taught you distributions in practice

**You need to extend:**

- Move from exact answers to estimates with uncertainty
- Think in whole arrays and shapes rather than single values and loops

## How deep to go

- Essential before Module 04 (marked Core): vectors, dot products, matrix multiplication, mean and variance, conditional probability, derivatives, gradients and gradient descent
- Useful while doing practical ML (marked Important): distributions, confidence intervals, hypothesis tests, covariance, cross-entropy, the chain rule on small networks
- Advanced, return later (marked Advanced): eigen-decomposition, SVD, second-order optimisation, matrix calculus beyond shapes
- Do not stall here. If you can compute a result in NumPy and explain what it means, move on

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Notation and numerical thinking

*Notation is a small programming language. Learn its syntax once and papers stop looking hostile.*

#### Reading mathematical notation `Core`

- [ ] Scalars, vectors and matrices in print
- [ ] Subscripts, superscripts and indices
- [ ] Summation notation as a loop
- [ ] Product notation
- [ ] Set membership and intervals
- [ ] Functions and composition
- [ ] argmax vs max
- [ ] Hat and bar conventions for estimates and means
- [ ] Expectation notation
- [ ] Greek letters used in ML

**Validate yourself:**

1. *Explain:* Translate "y-hat equals the sum over i of w_i times x_i, plus b" into code.
2. *Do:* For scores [0.1, 0.7, 0.2], give max and argmax.

#### Logarithms, exponents and numerical stability `Core`

- [ ] Exponential growth and decay
- [ ] Natural logarithm
- [ ] Log rules: product, quotient and power
- [ ] Why probabilities are multiplied in log space
- [ ] Overflow and underflow
- [ ] The log-sum-exp trick
- [ ] Adding a small epsilon safely
- [ ] Scientific notation and significant digits

**Validate yourself:**

1. *Explain:* Why do libraries sum log-probabilities instead of multiplying probabilities?
2. *Do:* Multiply 0.1 by itself 400 times in floats, then compute the sum of 400 logs of 0.1.

### 2. Vectors and geometry

*An embedding is a vector. Similarity search, attention and recommendation are all geometry on vectors.*

#### Vector operations `Core`

- [ ] Vectors as points, arrows and records
- [ ] Vector addition
- [ ] Scalar multiplication
- [ ] Linear combinations
- [ ] Dot products
- [ ] Dot product as projection
- [ ] Angle between vectors
- [ ] Orthogonality
- [ ] Unit vectors and normalisation
- [ ] Elementwise (Hadamard) product

**Validate yourself:**

1. *Explain:* What does a dot product of zero, a large positive value and a negative value mean geometrically?
2. *Do:* Compute the dot product and cosine of [3, 4] and [4, 3].

#### Norms and distances `Core`

- [ ] L2 (Euclidean) norm
- [ ] L1 (Manhattan) norm
- [ ] Max norm `Important`
- [ ] Euclidean distance
- [ ] Cosine similarity and cosine distance
- [ ] Relation between cosine and Euclidean for unit vectors
- [ ] Distances in high dimensions and concentration `Important`
- [ ] Choosing a distance for the problem

**Validate yourself:**

1. *Explain:* When do cosine similarity and dot product give the same ranking?
2. *Do:* Normalise [3, 4] and verify its length.

#### Vector spaces `Important`

- [ ] Vector spaces
- [ ] Span
- [ ] Linear independence
- [ ] Basis and coordinates
- [ ] Dimension
- [ ] Subspaces
- [ ] Projection onto a subspace `Advanced`
- [ ] Change of basis `Advanced`

**Validate yourself:**

1. *Explain:* What does it mean for two features to be linearly dependent, and why does it matter?
2. *Do:* Are [1, 2] and [2, 4] independent? What do they span?

### 3. Matrices and linear transformations

*A neural network layer is a matrix multiplication followed by a non-linearity. Shapes are the first thing to check in every model bug.*

#### Matrix operations `Core`

- [ ] Matrices as tables and as transformations
- [ ] Shape notation
- [ ] Matrix addition and scaling
- [ ] Matrix-vector multiplication
- [ ] Matrix multiplication
- [ ] The inner-dimension rule
- [ ] Non-commutativity
- [ ] Transpose
- [ ] Identity matrices
- [ ] Diagonal and symmetric matrices
- [ ] Batched matrix multiplication
- [ ] Computational cost of a matrix multiply

**Validate yourself:**

1. *Explain:* A batch has shape (32, 128) and a layer has weights of shape (128, 64). What is the output shape and what does each number mean?
2. *Do:* Multiply [[1, 2], [3, 4]] by [[0, 1], [1, 0]] and then swap the order.

#### Inverse, rank and linear systems `Important`

- [ ] Inverse
- [ ] Determinant as volume scaling
- [ ] Singular matrices
- [ ] Rank
- [ ] Solving Ax = b
- [ ] Why to use a solver rather than an explicit inverse
- [ ] Least squares
- [ ] Conditioning and numerical error `Advanced`
- [ ] Pseudo-inverse `Advanced`

**Validate yourself:**

1. *Explain:* Why is `np.linalg.solve(A, b)` preferred over `np.linalg.inv(A) @ b`?
2. *Do:* Is [[2, 4], [1, 2]] invertible?

#### Decompositions `Advanced`

- [ ] Eigenvalues and eigenvectors
- [ ] Geometric meaning of an eigenvector
- [ ] Eigen-decomposition of symmetric matrices
- [ ] Covariance matrix eigenvectors and PCA
- [ ] Singular value decomposition
- [ ] Low-rank approximation
- [ ] Why low rank makes LoRA possible
- [ ] Positive definite matrices `Optional`

**Validate yourself:**

1. *Explain:* What is an eigenvector of a matrix, in one sentence?
2. *Do:* Find the eigenvalues of [[2, 0], [0, 3]] and state the eigenvectors.
3. *Apply:* A 1000×1000 matrix is approximated by rank 8. How many numbers are stored before and after?

### 4. Descriptive statistics

*Before any model, you must be able to describe the data truthfully in a few numbers.*

#### Centre and spread `Core`

- [ ] Mean
- [ ] Median
- [ ] Mode
- [ ] When the median beats the mean
- [ ] Variance
- [ ] Standard deviation
- [ ] Population vs sample formulas (n vs n−1)
- [ ] Percentiles and quantiles
- [ ] Interquartile range
- [ ] Skewness
- [ ] Z-scores
- [ ] Weighted averages

**Validate yourself:**

1. *Explain:* Average latency is 120 ms but p99 is 4 s. Why is the mean misleading here?
2. *Do:* Compute mean, median and sample standard deviation of [2, 4, 4, 10].

#### Relationships between variables `Core`

- [ ] Covariance
- [ ] Correlation
- [ ] Pearson correlation
- [ ] Spearman rank correlation `Important`
- [ ] Correlation vs causation
- [ ] Confounding variables
- [ ] Simpson's paradox `Important`
- [ ] Covariance matrices
- [ ] Reading a scatter plot

**Validate yourself:**

1. *Explain:* Pearson correlation between x and y is zero. Are they unrelated?
2. *Do:* Two variables have covariance 12 and standard deviations 4 and 6. What is the correlation?

### 5. Probability

*Models output probabilities, and decisions built on them fail when conditional probability is misunderstood.*

#### Probability foundations `Core`

- [ ] Sample spaces and events
- [ ] Probability rules
- [ ] Complement rule
- [ ] Joint probability
- [ ] Marginal probability
- [ ] Independence
- [ ] Conditional probability
- [ ] The multiplication rule
- [ ] Law of total probability
- [ ] Bayes' theorem
- [ ] Prior, likelihood and posterior
- [ ] Base-rate neglect

**Validate yourself:**

1. *Explain:* What is the difference between P(A|B) and P(B|A)?
2. *Do:* A fraud detector catches 90% of fraud and flags 5% of normal transactions. 1% of transactions are fraud. What is P(fraud | flagged)?

#### Random variables and expectation `Core`

- [ ] Random variables
- [ ] Discrete vs continuous
- [ ] Probability mass functions
- [ ] Probability density functions
- [ ] Cumulative distribution functions
- [ ] Expected value
- [ ] Variance of a random variable
- [ ] Linearity of expectation
- [ ] Expected cost for decisions
- [ ] Monte Carlo estimation `Important`

**Validate yourself:**

1. *Explain:* Can a probability density be greater than 1?
2. *Do:* A retry succeeds with probability 0.8 each time. What is the expected number of attempts until success?

#### Probability distributions `Important`

- [ ] Probability distributions overview
- [ ] Bernoulli
- [ ] Binomial
- [ ] Categorical (the output of every classifier)
- [ ] Uniform
- [ ] Normal
- [ ] Standard normal and the 68–95–99.7 rule
- [ ] Poisson for counts
- [ ] Exponential for waiting times
- [ ] Log-normal for latencies and token counts
- [ ] Power laws in text
- [ ] Central limit theorem
- [ ] Law of large numbers

**Validate yourself:**

1. *Explain:* State the central limit theorem and one practical consequence.
2. *Do:* Simulate 10,000 means of 50 uniform samples and compare the spread with theory.

### 6. Inferential statistics

*"The new prompt is 2% better" is a statistical claim. This submodule teaches you to defend or reject it.*

#### Sampling and confidence intervals `Important`

- [ ] Sampling
- [ ] Population vs sample
- [ ] Random and stratified sampling
- [ ] Sampling bias
- [ ] Standard error
- [ ] Confidence intervals
- [ ] Correct interpretation of a 95% interval
- [ ] Interval for a proportion
- [ ] Bootstrap resampling
- [ ] How sample size changes width

**Validate yourself:**

1. *Explain:* What does a 95% confidence interval mean?
2. *Do:* A model is right on 80 of 100 cases. Give an approximate 95% interval for its accuracy.

#### Hypothesis testing `Important`

- [ ] Hypothesis testing
- [ ] Null and alternative hypotheses
- [ ] p-values
- [ ] Statistical significance
- [ ] Type I and type II errors
- [ ] Statistical power
- [ ] Effect size vs significance
- [ ] Paired vs unpaired comparisons
- [ ] Multiple comparisons and correction
- [ ] Permutation tests
- [ ] A/B test design
- [ ] Peeking and early stopping errors

**Validate yourself:**

1. *Explain:* A p-value is 0.03. What does it mean, and what does it not mean?
2. *Apply:* You try 20 prompt variants against a baseline and one reaches p < 0.05. Do you ship it?

### 7. Calculus for learning

*Training is calculus applied billions of times. You need the meaning of a gradient more than integration techniques.*

#### Derivatives `Core`

- [ ] Calculus motivation
- [ ] Functions and slopes
- [ ] Derivatives
- [ ] Derivative rules for powers, sums and products
- [ ] Derivatives of exp and log
- [ ] Numerical derivatives by finite differences
- [ ] Local minima and maxima
- [ ] Non-differentiable points (ReLU at zero)
- [ ] Integrals as area (awareness) `Optional`

**Validate yourself:**

1. *Explain:* What does it mean that the derivative of a loss with respect to a weight is −4?
2. *Do:* Differentiate f(x) = 3x² + 2x and evaluate at x = 2. Check with a finite difference.

#### Gradients and the chain rule `Core`

- [ ] Partial derivatives
- [ ] Gradients
- [ ] Gradient points to steepest ascent
- [ ] Chain rule
- [ ] Composed functions as computation graphs
- [ ] Backward accumulation of gradients
- [ ] Gradient of a squared error
- [ ] Gradient of sigmoid with cross-entropy
- [ ] Jacobians (awareness) `Advanced`
- [ ] Hessians (awareness) `Advanced`

**Validate yourself:**

1. *Explain:* Why does a network with many layers depend on the chain rule?
2. *Do:* For L = (w·x − y)² with w = 2, x = 3, y = 5, compute dL/dw.

### 8. Optimisation

*Every training failure you will debug is an optimisation story: step too large, too small, or in a noisy direction.*

#### Gradient descent `Core`

- [ ] Optimization as minimising a loss
- [ ] Gradient descent
- [ ] Learning rate
- [ ] Convergence, oscillation and divergence
- [ ] Batch, stochastic and mini-batch gradient descent
- [ ] Gradient noise
- [ ] Stopping criteria
- [ ] Feature scaling and conditioning
- [ ] Convex vs non-convex problems
- [ ] Saddle points `Important`

**Validate yourself:**

1. *Explain:* Loss goes 1.0, 3.2, 11, 45. What is the most likely cause?
2. *Do:* Run three steps of gradient descent on f(w) = w² from w = 4 with learning rate 0.25.

#### Beyond plain descent `Important`

- [ ] Momentum intuition
- [ ] Adaptive learning rates intuition
- [ ] Learning rate schedules
- [ ] Constrained optimisation and regularisation penalties
- [ ] Maximum likelihood estimation
- [ ] Maximum a posteriori and priors as regularisation `Advanced`
- [ ] Second-order methods (awareness) `Advanced`

**Validate yourself:**

1. *Explain:* How is minimising mean squared error related to maximum likelihood?
2. *Do:* Compare plain descent and momentum 0.9 on an elongated quadratic, counting steps to reach a loss below 0.001.

### 9. Information theory

*Cross-entropy is the loss that trains classifiers and language models. Perplexity and KL divergence come from the same idea.*

#### Entropy and cross-entropy `Core`

- [ ] Information content as surprise
- [ ] Entropy
- [ ] Bits vs nats
- [ ] Cross-entropy
- [ ] Cross-entropy with one-hot labels
- [ ] KL divergence
- [ ] Asymmetry of KL
- [ ] Softmax
- [ ] Softmax temperature
- [ ] Perplexity
- [ ] Mutual information `Advanced`

**Validate yourself:**

1. *Explain:* Why is cross-entropy loss only −log(p) of the correct class when labels are one-hot?
2. *Do:* A model gives the correct token probability 0.25. What are the loss in nats and the perplexity of that single prediction?

## Practical exercises

- Implement cosine similarity, softmax and cross-entropy from scratch and check them against a library
- Simulate the base-rate problem with random numbers and compare with Bayes' theorem
- Plot gradient descent on a simple quadratic for four learning rates and label which ones oscillate or diverge
- Bootstrap a confidence interval for the accuracy of two imaginary models on the same 200 examples

## Assessments

- Multiple choice (19 questions): `assessments/mcq/02-mathematics.md`
- Interview questions (10): `assessments/interview/02-mathematics.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/02-mathematics.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/02-mathematics.md`

## Related projects

- Project 02 — Exploratory Data Analysis: Late Deliveries: `projects/02-data-analysis/README.md`

## Completion criteria

- [ ] All 180 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 38 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can read a model's equations, predict the shape and meaning of every term, and judge whether a metric difference is real.
