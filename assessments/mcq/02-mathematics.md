# Multiple choice — Module 02: Mathematics for Machine Learning

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/02-mathematics.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · Notation and numerical thinking*

A language model assigns probability 0.1 to each of 500 tokens. Why is the total computed as a sum of logs?

- **A.** Sums are required by the softmax function
- **B.** The direct product underflows to zero in floating point
- **C.** Probabilities cannot be multiplied mathematically
- **D.** Logs give the model a smoother loss, which improves the predicted probabilities

## Question 2

*Beginner · Vectors and geometry*

Two embeddings point in the same direction, but one is twice as long. What is their cosine similarity?

- **A.** 2
- **B.** 0.5
- **C.** It depends on the number of dimensions
- **D.** 1

## Question 3

*Intermediate · Vectors and geometry*

For which vectors do Euclidean distance and cosine similarity always produce the same nearest-neighbour ranking?

- **A.** Any vectors produced by the same model
- **B.** Vectors normalised to unit length
- **C.** Vectors with only positive entries
- **D.** Vectors with fewer than 100 dimensions

## Question 4

*Beginner · Matrices and linear transformations*

X has shape (64, 300) and W has shape (300, 10). What is the shape of X @ W?

- **A.** (10, 64)
- **B.** (64, 10)
- **C.** The shapes are incompatible
- **D.** (300, 300)

## Question 5

*Intermediate · Matrices and linear transformations*

Why is np.linalg.solve(A, b) generally preferred over np.linalg.inv(A) @ b?

- **A.** It is faster and loses less numerical precision
- **B.** It works even when A is singular
- **C.** It removes the need to centre the data before the system is solved
- **D.** It returns an exact rational answer

## Question 6

*Advanced · Matrices and linear transformations*

A 4096×4096 weight update is restricted to the product of a 4096×16 and a 16×4096 matrix. Which statements are correct? (Select all that apply)

- **A.** It stores 131,072 numbers instead of about 16.8 million
- **B.** The product has shape (16, 16)
- **C.** The update has rank at most 16
- **D.** Any full-rank update can be represented exactly this way

## Question 7

*Beginner · Descriptive statistics*

Salaries in a dataset are 30k, 32k, 35k, 36k and 900k. Which single number best describes a typical salary?

- **A.** The maximum, 900k
- **B.** The median, 35k
- **C.** The standard deviation
- **D.** The mean, about 207k

## Question 8

*Intermediate · Descriptive statistics*

Ice cream sales and drowning incidents are strongly correlated. What is the best interpretation?

- **A.** Ice cream causes drowning
- **B.** A confounder, warm weather, influences both
- **C.** The correlation must be zero after normalisation
- **D.** The data must be wrong

## Question 9

*Intermediate · Probability*

A test detects 95% of cases and has a 5% false positive rate. The condition affects 1 in 1,000 people. A random person tests positive. Roughly how likely is it that they have the condition?

- **A.** About 2%
- **B.** 5%
- **C.** 50%
- **D.** 95%

## Question 10

*Intermediate · Probability*

Which quantity is the output of a softmax layer over 10 classes best described as?

- **A.** The parameters of a categorical distribution
- **B.** Calibrated frequencies by definition
- **C.** The expected number of examples for each class in the current batch
- **D.** A normal distribution over classes

## Question 11

*Advanced · Probability*

API latencies are strongly right-skewed. Which modelling choice is most reasonable?

- **A.** Treat latency as normal with the sample mean and deviation
- **B.** Treat latency as uniform between its minimum and maximum
- **C.** Treat the logarithm of latency as roughly normal
- **D.** Discard the slowest 5% and use a normal distribution

## Question 12

*Intermediate · Inferential statistics*

Model A scores 82% and model B 84% on the same 100 test questions. What is the best conclusion?

- **A.** The models are identical
- **B.** B is better, because both models answered the same questions under equal conditions
- **C.** The difference is within noise; use more data or a paired comparison
- **D.** A is better because lower scores overfit less

## Question 13

*Advanced · Inferential statistics*

A team checks its A/B test daily and stops as soon as p < 0.05. What is the consequence?

- **A.** Nothing, since p-values remain valid at any time
- **B.** The effect size becomes exactly unbiased
- **C.** The test loses all power
- **D.** The real false positive rate rises well above 5%

## Question 14

*Beginner · Calculus for learning*

The partial derivative of the loss with respect to weight w is +2. What will one gradient descent step do to w?

- **A.** Decrease it
- **B.** Set it to 2
- **C.** Increase it
- **D.** Leave it unchanged

## Question 15

*Intermediate · Calculus for learning*

For L = (w·x − y)² with w = 1, x = 2 and y = 4, what is dL/dw?

- **A.** −4
- **B.** 4
- **C.** 8
- **D.** −8

## Question 16

*Beginner · Optimisation*

Training loss oscillates wildly and then becomes NaN. Which change should you try first?

- **A.** Increase the model size
- **B.** Lower the learning rate
- **C.** Train for more epochs
- **D.** Remove feature scaling

## Question 17

*Advanced · Optimisation*

Why does standardising features usually speed up gradient descent for linear models?

- **A.** It makes the loss surface more evenly curved, so one learning rate suits all directions
- **B.** It adds new information to the gradients, which lets the model find a better minimum than without scaling
- **C.** It makes a non-convex loss convex
- **D.** It reduces the number of parameters

## Question 18

*Intermediate · Information theory*

A classifier assigns probability 0.01 to the true class. What does cross-entropy do?

- **A.** Produces a loss near zero because the probability is small
- **B.** Produces a large loss, about 4.6 nats
- **C.** Produces a loss of 0.99
- **D.** Ignores it unless the predicted class changes

## Question 19

*Advanced · Information theory*

KL divergence from P to Q is being used to compare two distributions. Which statement is true?

- **A.** It is a symmetric distance satisfying the triangle inequality
- **B.** It is generally different from KL from Q to P, and it can be infinite if Q is zero where P is not
- **C.** It is always between 0 and 1
- **D.** It equals entropy when P and Q are identical
