# Interview questions — Module 02: Mathematics for Machine Learning

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/02-mathematics.md`

## 1. Explain the dot product and why it appears everywhere in machine learning.

*Beginner · Vectors and geometry*

**Follow-up questions**

- When would you prefer the raw dot product to cosine?
- What does orthogonality mean for features?
- What is the cost of one dot product in d dimensions?

**Scenario:** A search system returns long documents for almost every query. It ranks by raw dot product. What might be happening?

## 2. How do you check whether a matrix multiplication in a model is correct?

*Beginner · Matrices and linear transformations*

**Follow-up questions**

- What does broadcasting do that can hide an error?
- Why is matrix multiplication not commutative?
- What is the cost of multiplying (n×m) by (m×p)?

**Scenario:** A model trains without errors, but a transposed square weight matrix was used. How would you detect it?

## 3. Explain Bayes' theorem to a product manager using an alerting example.

*Intermediate · Probability*

**Follow-up questions**

- What would raise that 15%?
- How does this relate to precision?
- What happens when the base rate changes?

**Scenario:** A moderation model shows 95% precision in the lab on a balanced dataset and 20% in production. Explain why without blaming the model.

## 4. Your new model scores 1.5 points higher on an internal benchmark of 400 examples. How do you decide whether that is real?

*Intermediate · Inferential statistics*

**Follow-up questions**

- What if you compared 15 variants?
- How would you choose the benchmark size?
- When would you ship without significance?

**Scenario:** A stakeholder wants to announce the improvement tomorrow. The interval is −0.8 to +3.9. What do you say?

## 5. What is a gradient, and how does the chain rule make training deep networks possible?

*Intermediate · Calculus for learning*

**Follow-up questions**

- Why reverse mode rather than forward mode?
- What are vanishing gradients in this picture?
- How would you verify a hand-written gradient?

**Scenario:** A custom loss trains, but results are poor. Describe a numerical gradient check and what you would expect to see.

## 6. Describe how the learning rate affects training and how you would choose one.

*Intermediate · Optimisation*

**Follow-up questions**

- What changes when you double the batch size?
- Why use a log scale for the sweep?
- How do you recognise a plateau compared with a learning rate that is too low?

**Scenario:** Two runs with the same configuration end at different losses. Which sources of randomness do you consider?

## 7. Why is cross-entropy used for classification rather than mean squared error?

*Intermediate · Information theory*

**Follow-up questions**

- What is label smoothing?
- How does perplexity relate?
- What happens with noisy labels?

**Scenario:** A binary classifier trained with squared error is stuck predicting 0.99 for some negatives. Explain the mechanism.

## 8. What are eigenvectors and the SVD useful for in AI engineering?

*Advanced · Matrices and linear transformations*

**Follow-up questions**

- How do you choose how many components to keep?
- What is lost by truncation?
- Why must data be centred before PCA?

**Scenario:** You need to reduce 1536-dimensional embeddings to 256 to cut memory. Which options exist and how would you measure the damage?

## 9. Explain statistical power and how it changes the way you design an evaluation set.

*Advanced · Inferential statistics*

**Follow-up questions**

- What is the cost of an overpowered test?
- How does pairing help?
- How would you treat repeated stochastic generations of one example?

**Scenario:** Leadership asks why the evaluation needs 1,500 labelled examples. Give the argument in two minutes.

## 10. When is the mean a bad summary, and what do you report instead?

*Beginner · Descriptive statistics*

**Follow-up questions**

- Can you average p95 values across servers?
- What does the gap between mean and median tell you?
- When does total cost matter more than typical cost?

**Scenario:** Average cost per request doubled overnight while the median stayed flat. What do you look for?
