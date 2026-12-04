# Interview answers — Module 02: Mathematics for Machine Learning

## 1. Explain the dot product and why it appears everywhere in machine learning.

**Short answer (what must be in the first 30 seconds):** It multiplies matching components and sums them, measuring how strongly two vectors align, scaled by their lengths.

**Detailed answer:** A linear model is a dot product between weights and features. A neural layer is many dot products at once. Attention scores are dot products between queries and keys, and vector search ranks documents by them. Dividing by both norms gives cosine similarity, which removes the effect of length.

**Be ready for:** When would you prefer the raw dot product to cosine? What does orthogonality mean for features? What is the cost of one dot product in d dimensions?

## 2. How do you check whether a matrix multiplication in a model is correct?

**Short answer (what must be in the first 30 seconds):** Check that inner dimensions match, then say what each remaining axis means.

**Detailed answer:** Write shapes with names, for example (batch, features) @ (features, hidden) → (batch, hidden). Shape agreement is necessary but not sufficient: a square matrix applied in the wrong orientation still multiplies. Checking with a tiny hand-computed example catches the silent cases.

**Be ready for:** What does broadcasting do that can hide an error? Why is matrix multiplication not commutative? What is the cost of multiplying (n×m) by (m×p)?

## 3. Explain Bayes' theorem to a product manager using an alerting example.

**Short answer (what must be in the first 30 seconds):** It updates a prior belief with evidence. For rare problems, most alerts are false even when the detector is good.

**Detailed answer:** If 1% of transactions are fraud, the detector catches 90% and wrongly flags 5% of normal ones, then out of 10,000 transactions we expect 90 true alerts and 495 false alerts. Only about 15% of alerts are real. Counting people rather than manipulating percentages makes the idea land.

**Be ready for:** What would raise that 15%? How does this relate to precision? What happens when the base rate changes?

## 4. Your new model scores 1.5 points higher on an internal benchmark of 400 examples. How do you decide whether that is real?

**Short answer (what must be in the first 30 seconds):** Compare on the same examples, compute a paired interval by bootstrap or a McNemar-style test, and judge the practical size as well.

**Detailed answer:** Pairing removes variation caused by example difficulty. Resample examples with replacement thousands of times, compute the difference each time, and read the 2.5 and 97.5 percentiles. If the interval includes zero, the evidence is weak. For generative systems, also repeat runs to separate sampling noise from model differences.

**Be ready for:** What if you compared 15 variants? How would you choose the benchmark size? When would you ship without significance?

## 5. What is a gradient, and how does the chain rule make training deep networks possible?

**Short answer (what must be in the first 30 seconds):** The vector of partial derivatives, pointing towards the steepest increase in loss. The chain rule decomposes it through layers.

**Detailed answer:** Each operation knows only its local derivative. Working backward from the loss, the incoming gradient is multiplied by the local derivative and passed on. This reverse accumulation computes all parameter gradients at a cost comparable to a small multiple of the forward pass, which is what makes millions of parameters feasible.

**Be ready for:** Why reverse mode rather than forward mode? What are vanishing gradients in this picture? How would you verify a hand-written gradient?

## 6. Describe how the learning rate affects training and how you would choose one.

**Short answer (what must be in the first 30 seconds):** Too low is slow or gets stuck, too high oscillates or diverges. Choose with a short sweep on a log scale and use a schedule.

**Detailed answer:** Run brief trainings across values such as 1e-5 to 1e-1, plot loss against rate, and choose a value somewhat below the point where the loss starts to rise. Warm-up helps when early gradients are unstable, and decay helps the final convergence. The right rate depends on batch size, optimiser and feature scale, so it does not transfer blindly.

**Be ready for:** What changes when you double the batch size? Why use a log scale for the sweep? How do you recognise a plateau compared with a learning rate that is too low?

## 7. Why is cross-entropy used for classification rather than mean squared error?

**Short answer (what must be in the first 30 seconds):** It matches maximum likelihood for categorical outcomes and gives strong gradients for confident mistakes.

**Detailed answer:** With softmax or sigmoid outputs, squared error multiplies the gradient by the derivative of the activation, which is near zero when the model is confidently wrong, so learning stalls. With cross-entropy that term cancels, leaving the simple gradient (prediction − label). It also has a clear meaning as the extra surprise of using the model's distribution instead of the true one.

**Be ready for:** What is label smoothing? How does perplexity relate? What happens with noisy labels?

## 8. What are eigenvectors and the SVD useful for in AI engineering?

**Short answer (what must be in the first 30 seconds):** They reveal the main directions of a transformation or dataset, giving compression, PCA and low-rank adaptation.

**Detailed answer:** The covariance matrix's top eigenvectors are the directions of greatest variance, which PCA keeps. The SVD writes any matrix as a sum of rank-one parts ordered by importance, so truncating it gives the best low-rank approximation in the least-squares sense. LoRA assumes that the weight change needed for a task is approximately low rank and learns two thin factors instead of a full matrix.

**Be ready for:** How do you choose how many components to keep? What is lost by truncation? Why must data be centred before PCA?

## 9. Explain statistical power and how it changes the way you design an evaluation set.

**Short answer (what must be in the first 30 seconds):** Power is the probability of detecting a real effect of a given size. Small sets cannot detect small improvements.

**Detailed answer:** Power grows with sample size and effect size and falls with variance. If a one-point improvement matters, a set of 100 examples cannot show it, because the standard error of accuracy near 80% is 4 points. Decide the smallest difference worth acting on, then size the set, reduce variance by pairing, and stratify so that rare but important cases have enough examples.

**Be ready for:** What is the cost of an overpowered test? How does pairing help? How would you treat repeated stochastic generations of one example?

## 10. When is the mean a bad summary, and what do you report instead?

**Short answer (what must be in the first 30 seconds):** With skew or outliers. Report the median and percentiles, and show the distribution.

**Detailed answer:** Latency, cost per request and token counts are right-skewed, so a few values dominate the mean. Percentiles describe user experience directly. The mean is still the right number for totals: average cost times volume gives the bill, which the median does not.

**Be ready for:** Can you average p95 values across servers? What does the gap between mean and median tell you? When does total cost matter more than typical cost?
