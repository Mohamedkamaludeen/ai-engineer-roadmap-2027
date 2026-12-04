# Answer key — Module 02: Mathematics for Machine Learning

## Question 1: B

*A language model assigns probability 0.1 to each of 500 tokens. Why is the total computed as a sum of logs?*

Log space turns products into sums and keeps values in a safe range. Ordering is preserved because log is increasing.

- **A** is wrong. Softmax normalises scores and places no demand on how sequences are combined.
- **B** is correct. 0.1 to the power 500 is far below the smallest representable double.
- **C** is wrong. They can; the problem is finite numerical precision.
- **D** is wrong. Logs change the representation of the number, not the quality of the prediction.

## Question 2: D

*Two embeddings point in the same direction, but one is twice as long. What is their cosine similarity?*

Cosine similarity ignores magnitude. If magnitude carries meaning, use the dot product and make sure the embedding model was trained for it.

- **A** is wrong. Cosine is bounded by −1 and 1; the length ratio does not appear.
- **B** is wrong. This confuses the length ratio with similarity.
- **C** is wrong. The formula normalises by both lengths whatever the dimension.
- **D** is correct. Cosine depends only on the angle, which is zero.

## Question 3: B

*For which vectors do Euclidean distance and cosine similarity always produce the same nearest-neighbour ranking?*

This identity lets a vector index built for one metric serve another, provided you normalise both stored and query vectors.

- **A** is wrong. Not unless the model or your code normalises its output.
- **B** is correct. For unit vectors, squared distance equals 2 − 2·cosine, so one is a decreasing function of the other.
- **C** is wrong. Positive vectors can still differ in length, which affects Euclidean distance.
- **D** is wrong. Dimension does not make the measures agree.

## Question 4: B

*X has shape (64, 300) and W has shape (300, 10). What is the shape of X @ W?*

Say the meaning as well as the numbers: 64 examples in, 64 examples with 10 scores each out.

- **A** is wrong. The batch dimension stays first in this order.
- **B** is correct. The inner dimensions match and disappear; the outer dimensions remain.
- **C** is wrong. 300 matches 300, so the product is defined.
- **D** is wrong. This would be the shape of X transposed times X.

## Question 5: A

*Why is np.linalg.solve(A, b) generally preferred over np.linalg.inv(A) @ b?*

The explicit inverse is rarely what you need. Ask for the solution instead.

- **A** is correct. Factorisation solves the system without forming the inverse.
- **B** is wrong. Both fail for singular matrices; least squares or a pseudo-inverse is needed.
- **C** is wrong. Centring is a separate modelling step.
- **D** is wrong. Results are still floating point.

## Question 6: A, C

*A 4096×4096 weight update is restricted to the product of a 4096×16 and a 16×4096 matrix. Which statements are correct? (Select all that apply)*

This is the arithmetic behind LoRA: the hypothesis is that useful adaptation lives in a low-rank subspace.

- **A** is correct. 2 × 4096 × 16 = 131,072 against 4096² = 16,777,216.
- **B** is wrong. The inner 16s cancel, leaving 4096×4096.
- **C** is correct. The rank of a product cannot exceed the smaller inner dimension.
- **D** is wrong. Restricting the rank restricts which updates are reachable.

## Question 7: B

*Salaries in a dataset are 30k, 32k, 35k, 36k and 900k. Which single number best describes a typical salary?*

Use the median for skewed data, and report spread with the interquartile range.

- **A** is wrong. This describes the extreme, not the typical case.
- **B** is correct. It is unaffected by how extreme the largest value is.
- **C** is wrong. It measures spread, not centre.
- **D** is wrong. One outlier moves the mean above every ordinary value.

## Question 8: B

*Ice cream sales and drowning incidents are strongly correlated. What is the best interpretation?*

In ML the same trap appears as features that predict the label in history but fail after an intervention.

- **A** is wrong. Correlation alone cannot establish a causal direction.
- **B** is correct. Hot days increase swimming and ice cream purchases independently.
- **C** is wrong. Scaling does not change Pearson correlation.
- **D** is wrong. Strong correlations through a shared cause are common and real.

## Question 9: A

*A test detects 95% of cases and has a 5% false positive rate. The condition affects 1 in 1,000 people. A random person tests positive. Roughly how likely is it that they have the condition?*

Rare events make most alerts false even with a good detector. Precision depends on the base rate, so report it at the real prevalence.

- **A** is correct. 0.00095 / (0.00095 + 0.04995) ≈ 1.9%.
- **B** is wrong. This is the false positive rate, not the posterior.
- **C** is wrong. This would need a prior near 5%, not 0.1%.
- **D** is wrong. This is P(positive | condition), the reverse conditional.

## Question 10: A

*Which quantity is the output of a softmax layer over 10 classes best described as?*

Distinguishing a valid distribution from a calibrated one matters when probabilities drive decisions.

- **A** is correct. Ten non-negative values that sum to 1, one per class.
- **B** is wrong. Softmax guarantees a valid distribution, not that 0.8 is right 80% of the time.
- **C** is wrong. Softmax normalises scores for one example and says nothing about counts.
- **D** is wrong. Classes are discrete and unordered.

## Question 11: C

*API latencies are strongly right-skewed. Which modelling choice is most reasonable?*

Match the distribution to the mechanism, and check by plotting the log-transformed data.

- **A** is wrong. This predicts impossible negative latencies and underestimates the tail.
- **B** is wrong. A uniform model ignores the concentration at low values.
- **C** is correct. Multiplicative effects tend to create log-normal shapes.
- **D** is wrong. The tail is usually what the service objective is about.

## Question 12: C

*Model A scores 82% and model B 84% on the same 100 test questions. What is the best conclusion?*

Pair the results question by question, since the disagreements carry the information, and report an interval.

- **A** is wrong. Failing to show a difference is not evidence of equality.
- **B** is wrong. Two questions decide this difference.
- **C** is correct. The standard error of each accuracy is near 4 points at n = 100.
- **D** is wrong. A test score says nothing like that on its own.

## Question 13: D

*A team checks its A/B test daily and stops as soon as p < 0.05. What is the consequence?*

Fix the sample size in advance, or use a sequential method designed for repeated looks.

- **A** is wrong. Standard p-values assume one analysis at a fixed sample size.
- **B** is wrong. Early stopping tends to exaggerate the effect.
- **C** is wrong. Power is not the main problem; spurious wins are.
- **D** is correct. Each look is another chance to cross the threshold by luck.

## Question 14: A

*The partial derivative of the loss with respect to weight w is +2. What will one gradient descent step do to w?*

Update rule: w ← w − η·∂L/∂w. The minus sign is the whole idea of descent.

- **A** is correct. The update subtracts learning rate times gradient.
- **B** is wrong. The gradient sets direction and relative size, not the new value.
- **C** is wrong. Moving along the gradient increases the loss.
- **D** is wrong. Only a zero gradient leaves the weight unchanged.

## Question 15: D

*For L = (w·x − y)² with w = 1, x = 2 and y = 4, what is dL/dw?*

The chain rule gives outer derivative 2(wx − y) times inner derivative x. Verify such results with a finite difference.

- **A** is wrong. This forgets the inner derivative x = 2 from the chain rule.
- **B** is wrong. This is the loss value itself.
- **C** is wrong. The sign is wrong; the prediction is below the target.
- **D** is correct. 2·(2 − 4)·2 = −8.

## Question 16: B

*Training loss oscillates wildly and then becomes NaN. Which change should you try first?*

Divergence is a step-size symptom until proven otherwise. Also check the inputs for NaN and extreme values.

- **A** is wrong. Capacity is unrelated to divergence and may worsen it.
- **B** is correct. Overshooting steps grow until values overflow.
- **C** is wrong. More steps of a diverging process do not help.
- **D** is wrong. Unscaled features make the problem more badly conditioned.

## Question 17: A

*Why does standardising features usually speed up gradient descent for linear models?*

The technical term is the condition number: the ratio between the steepest and flattest curvature.

- **A** is correct. Very different scales create long narrow valleys in which steps zigzag.
- **B** is wrong. Scaling changes the path and speed, not the information.
- **C** is wrong. The linear model with squared error was already convex.
- **D** is wrong. The parameter count is unchanged.

## Question 18: B

*A classifier assigns probability 0.01 to the true class. What does cross-entropy do?*

Confident mistakes are punished heavily, which is why mislabelled data can dominate training.

- **A** is wrong. A small probability on the true class is the bad case.
- **B** is correct. −ln(0.01) ≈ 4.605.
- **C** is wrong. That is 1 − p, a linear penalty, not the logarithmic one.
- **D** is wrong. The loss depends on probability, not only on argmax.

## Question 19: B

*KL divergence from P to Q is being used to compare two distributions. Which statement is true?*

The asymmetry matters in distillation, alignment penalties and drift detection, where the choice of reference changes the result.

- **A** is wrong. It satisfies neither property, so it is not a metric.
- **B** is correct. KL weights log ratios by P and is not symmetric.
- **C** is wrong. It is non-negative but unbounded.
- **D** is wrong. It equals zero; cross-entropy would equal the entropy.
