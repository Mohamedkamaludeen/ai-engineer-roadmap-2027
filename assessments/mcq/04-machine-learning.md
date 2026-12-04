# Multiple choice — Module 04: Machine Learning Fundamentals

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/04-machine-learning.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · What machine learning is*

A language model is pretrained by predicting the next token of raw text. Which type of learning is this?

- **A.** Reinforcement learning
- **B.** Self-supervised learning
- **C.** Supervised learning with human labels
- **D.** Unsupervised clustering

## Question 2

*Beginner · What machine learning is*

Which problem is least suitable for machine learning?

- **A.** Calculating VAT from a fixed legal table
- **B.** Ranking products for a user
- **C.** Detecting spam messages in a large email system
- **D.** Estimating the delivery time of parcels from the history of similar routes

## Question 3

*Intermediate · The modelling workflow*

You call StandardScaler().fit_transform(X) on all data and then run cross_val_score on a classifier. What is wrong?

- **A.** Scaling changes the labels, so the folds no longer contain the same classes
- **B.** Validation rows influenced the scaling statistics
- **C.** The classifier will receive too many features
- **D.** Cross-validation requires unscaled data

## Question 4

*Intermediate · The modelling workflow*

You forecast weekly demand. Which validation scheme is appropriate?

- **A.** Leave-one-out on random weeks
- **B.** Train on earlier weeks and validate on later weeks, rolling forward
- **C.** Shuffled 10-fold cross-validation
- **D.** Training and validating on the same final weeks

## Question 5

*Beginner · Features and preprocessing*

Which model's predictions do not change when a feature is multiplied by 1,000?

- **A.** Decision tree
- **B.** k-nearest neighbours
- **C.** Ridge regression
- **D.** Support vector machine with an RBF kernel

## Question 6

*Intermediate · Features and preprocessing*

A product category appears for the first time in production and the service returns 500. Which training-time choice avoids this?

- **A.** Dropping categorical features
- **B.** pd.get_dummies on each request
- **C.** LabelEncoder on the feature, fitted on training data and saved together with the model
- **D.** OneHotEncoder(handle_unknown="ignore") inside the saved pipeline

## Question 7

*Intermediate · Generalisation*

Training error is 18% and validation error is 19%, while people achieve 3%. What should you try?

- **A.** A more flexible model or better features
- **B.** Early stopping at an earlier step
- **C.** Stronger regularisation
- **D.** Collect ten times more data of the same kind

## Question 8

*Intermediate · Generalisation*

What is a typical effect of L1 regularisation compared with L2?

- **A.** Some coefficients become exactly zero
- **B.** The model can no longer overfit
- **C.** Coefficients grow as the penalty increases
- **D.** All coefficients become equal

## Question 9

*Advanced · Generalisation*

After 400 tuning trials on one validation set, the best score is 0.91, but the untouched test set gives 0.86. What happened?

- **A.** The search overfitted the validation set
- **B.** The test set must be corrupted
- **C.** Cross-validation would guarantee identical scores
- **D.** The model is underfitting

## Question 10

*Beginner · Linear models and neighbours*

What does logistic regression output before any threshold is applied?

- **A.** The distance between the example and the decision boundary in the original units
- **B.** An estimated probability from the sigmoid of a linear score
- **C.** An unbounded number with no interpretation
- **D.** The predicted class label only

## Question 11

*Advanced · Linear models and neighbours*

Two nearly identical features are used in an unregularised linear regression. What is the main consequence?

- **A.** Predictions always get much worse
- **B.** Coefficients become unstable and hard to interpret, although predictions may be fine
- **C.** The model cannot be trained at all
- **D.** The intercept becomes zero

## Question 12

*Beginner · Trees and ensembles*

Why does a random forest use a random subset of features at each split?

- **A.** To make trees less correlated so that averaging removes more variance
- **B.** To remove the need for a validation set
- **C.** To guarantee that every feature is used equally
- **D.** To make each tree more accurate on its own

## Question 13

*Intermediate · Trees and ensembles*

In gradient boosting you halve the learning rate. What should you normally change with it?

- **A.** Increase the number of trees, with early stopping
- **B.** Reduce the number of trees by half
- **C.** Remove the validation set
- **D.** Reduce the maximum depth of the trees, because smaller steps need simpler trees

## Question 14

*Advanced · Trees and ensembles*

Impurity-based importance ranks a random customer id column first. Why?

- **A.** Customer ids are truly predictive of future customers
- **B.** Random forests cannot use numeric columns
- **C.** High-cardinality features offer many split points and can fit noise
- **D.** The importance is computed on the test set

## Question 15

*Intermediate · Unsupervised learning*

Customers are described by age (18–90) and annual spend (0–50,000). K-means without scaling mostly separates by spend. Why?

- **A.** Euclidean distance is dominated by the feature with the largest range
- **B.** Age is not a valid clustering feature
- **C.** K-means requires categorical data
- **D.** K-means ignores the first column

## Question 16

*Beginner · Evaluation*

A disease screening test must miss as few sick people as possible. Which metric should be prioritised?

- **A.** Precision
- **B.** Accuracy
- **C.** Specificity, because healthy people should not be worried without reason
- **D.** Recall

## Question 17

*Intermediate · Evaluation*

A false negative costs 200 and a false positive costs 10. Probabilities are calibrated. Which threshold minimises expected cost?

- **A.** About 0.95
- **B.** About 0.048
- **C.** It cannot be computed without the AUC
- **D.** 0.5

## Question 18

*Advanced · Evaluation*

Model A has AUC 0.91 and B has 0.89. At the operating point where you can review 200 alerts a day, B finds more true cases. Which do you ship?

- **A.** The average of both probabilities, without testing
- **B.** A, because the area under the curve considers all thresholds and is therefore more reliable
- **C.** B, because performance at the operating point is what matters
- **D.** Neither, since the metrics contradict each other

## Question 19

*Intermediate · Classical ML and LLMs*

You have 40 clean numeric columns and 300,000 labelled rows. Which starting point is the most reasonable?

- **A.** A large transformer trained from scratch
- **B.** Gradient-boosted trees with a logistic regression baseline
- **C.** K-means, because it needs no labels
- **D.** Prompting an LLM with each row as text
