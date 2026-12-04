# Module 04 — Machine Learning Fundamentals

Frame problems, build baselines, train and compare classical models with scikit-learn, evaluate them with the right metric, and explain why they work. Classical ML remains the best tool for most tabular problems.

**Stage:** Data & ML Engineer · **Milestone:** You can take a business question to a validated, explained and reproducible model, and say when a simple rule is better.

## Learning objectives

- Translate a business decision into a learning problem with a target, unit of prediction and cost of error
- Build leakage-free scikit-learn pipelines for preprocessing, training and tuning
- Explain how the main algorithm families work, fail and compare
- Choose metrics and thresholds from the cost of mistakes
- Diagnose overfitting, underfitting and data problems from learning curves and error analysis
- Distinguish classical ML engineering from LLM application engineering and choose between them

## Prerequisites

- Module 02: Core topics in vectors, probability, gradients and optimisation
- Module 03: pandas, dataset splitting and leakage

## What changes for a software engineer

**You can reuse:**

- Baselines and A/B thinking resemble performance engineering: measure before optimising
- A scikit-learn pipeline is a composable interface with fit, transform and predict, and it can be tested as one

**You need to extend:**

- Requirements include an acceptable error rate, not only behaviour
- The artefact is code plus data plus learned parameters, and all three must be versioned
- "Works on my test set" is a statistical claim that expires when the world changes

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. What machine learning is

*Choosing the right type of problem matters more than choosing the algorithm.*

#### Landscape and problem types `Core`

- [ ] What machine learning is
- [ ] AI vs ML vs DL
- [ ] Rules vs learned models
- [ ] Supervised learning
- [ ] Unsupervised learning
- [ ] Semi-supervised learning
- [ ] Self-supervised learning (how LLMs learn)
- [ ] Reinforcement learning
- [ ] Regression
- [ ] Classification
- [ ] Clustering
- [ ] Dimensionality reduction
- [ ] Ranking and recommendation `Important`
- [ ] Anomaly detection `Important`

**Validate yourself:**

1. *Explain:* When should you not use machine learning?
2. *Apply:* Classify these tasks: predict delivery minutes, group customers without labels, flag spam, learn to play a game by trial.

#### Framing a problem `Core`

- [ ] Unit of prediction
- [ ] Features and labels
- [ ] Defining the target precisely
- [ ] Label delay
- [ ] Prediction moment and available data
- [ ] Cost of false positives and false negatives
- [ ] Success metric vs business metric
- [ ] Baseline models
- [ ] Feasibility check
- [ ] Human performance as a reference `Important`

**Validate yourself:**

1. *Explain:* "Predict churn" is not yet a learning problem. What is missing?
2. *Do:* Write a one-paragraph problem frame for predicting late deliveries.

### 2. The modelling workflow

*This workflow is the same for every algorithm. Master it once with scikit-learn.*

#### Training, validation and testing `Core`

- [ ] Training
- [ ] Validation
- [ ] Testing
- [ ] Train/test split
- [ ] Cross-validation
- [ ] Stratified and grouped folds
- [ ] Time-series cross-validation
- [ ] Nested cross-validation `Advanced`
- [ ] Generalisation
- [ ] Random seeds and repeatability
- [ ] Final refit on all training data

**Validate yourself:**

1. *Explain:* Why is cross-validation better than one validation split on small datasets?
2. *Do:* Run 5-fold cross-validation on a classifier and report mean and standard deviation.

#### scikit-learn as a framework `Core`

- [ ] Estimator API: fit, predict and predict_proba
- [ ] Transformers: fit, transform
- [ ] Pipeline
- [ ] ColumnTransformer
- [ ] Why pipelines prevent leakage
- [ ] Scoring functions
- [ ] Saving models with joblib and version risks
- [ ] Custom transformers `Important`
- [ ] Reproducible configuration
- [ ] Inspecting fitted attributes

**Validate yourself:**

1. *Explain:* Why must preprocessing be inside the pipeline passed to cross-validation?
2. *Do:* Build a pipeline that scales numeric columns, one-hot encodes categories and fits logistic regression.

### 3. Features and preprocessing

*On tabular problems, better features usually beat a fancier algorithm.*

#### Preprocessing `Core`

- [ ] Data preprocessing
- [ ] Normalization (min-max)
- [ ] Standardization (z-score)
- [ ] Which models need scaling
- [ ] Encoding
- [ ] One-hot encoding
- [ ] Ordinal encoding
- [ ] Target encoding and its leakage risk `Important`
- [ ] High-cardinality categories
- [ ] Handling unseen categories at prediction time
- [ ] Imputation inside the pipeline
- [ ] Text features with TF-IDF (preview)

**Validate yourself:**

1. *Explain:* Which of these need scaled inputs: logistic regression with regularisation, random forest, k-nearest neighbours?
2. *Do:* Configure one-hot encoding to survive a category never seen in training.

#### Feature engineering and selection `Core`

- [ ] Feature engineering
- [ ] Ratios, differences and counts
- [ ] Date and cyclical features
- [ ] Aggregations over history
- [ ] Interaction terms
- [ ] Binning `Important`
- [ ] Domain knowledge as a feature source
- [ ] Feature selection
- [ ] Filter, wrapper and embedded methods
- [ ] Removing redundant features
- [ ] Permutation importance
- [ ] Stability of selected features `Important`

**Validate yourself:**

1. *Explain:* Why can adding many weak features hurt a model?
2. *Do:* Encode hour of day so that 23:00 and 00:00 are close.

### 4. Generalisation

*Almost every decision in training is a trade between fitting the data and fitting the noise.*

#### Bias, variance and regularization `Core`

- [ ] Overfitting
- [ ] Underfitting
- [ ] Bias-variance trade-off
- [ ] Training vs validation curves
- [ ] Learning curves by data size
- [ ] Model capacity
- [ ] Regularization
- [ ] L1 (lasso) and sparsity
- [ ] L2 (ridge) and shrinkage
- [ ] Elastic net `Important`
- [ ] Early stopping
- [ ] More data vs better features
- [ ] Double descent (awareness) `Advanced`

**Validate yourself:**

1. *Explain:* Training score is 0.99 and validation is 0.72. Name the problem and three fixes.
2. *Do:* Plot validation score against tree depth from 1 to 20 and choose a depth.

#### Hyperparameters and model selection `Core`

- [ ] Hyperparameters vs parameters
- [ ] Grid search
- [ ] Random search
- [ ] Bayesian optimisation `Important`
- [ ] Search spaces on a log scale
- [ ] Model selection
- [ ] Comparing against the baseline
- [ ] Overfitting the validation set
- [ ] Complexity, latency and interpretability as criteria
- [ ] Recording experiments

**Validate yourself:**

1. *Explain:* Why does random search often beat grid search for the same budget?
2. *Do:* Run a 30-trial random search over a gradient boosting model and report the three best configurations.

### 5. Linear models and neighbours

*Simple models are strong baselines, easy to explain and cheap to serve.*

#### Linear and logistic regression `Core`

- [ ] Linear regression
- [ ] Assumptions and residual plots
- [ ] Interpreting coefficients
- [ ] Multicollinearity
- [ ] Logistic regression
- [ ] The sigmoid and log-odds
- [ ] Decision boundary
- [ ] Odds ratios `Important`
- [ ] Multiclass strategies
- [ ] Linear models on sparse text features

**Validate yourself:**

1. *Explain:* In a logistic regression, a standardised feature has coefficient 0.7. What does it mean?
2. *Do:* Fit ridge regression with three regularisation strengths and show the coefficients shrinking.

#### Margin, distance and probabilistic models `Important`

- [ ] Support vector machines
- [ ] Margins and support vectors
- [ ] Kernel trick
- [ ] K-nearest neighbors
- [ ] Choosing k and distance
- [ ] Cost of prediction in k-NN
- [ ] Naive Bayes
- [ ] The independence assumption
- [ ] Laplace smoothing
- [ ] When each is a sensible choice

**Validate yourself:**

1. *Explain:* Why can Naive Bayes classify text well although its independence assumption is false?
2. *Do:* Classify with k = 1 and k = 50 on noisy data and compare the train and test scores.

### 6. Trees and ensembles

*Gradient-boosted trees are the default for tabular data in industry.*

#### Decision trees and forests `Core`

- [ ] Decision trees
- [ ] Splits and impurity (Gini, entropy)
- [ ] Depth and leaf size
- [ ] Why single trees overfit
- [ ] Ensemble methods
- [ ] Bagging
- [ ] Random forests
- [ ] Feature subsampling
- [ ] Out-of-bag estimates
- [ ] Impurity-based importance and its bias

**Validate yourself:**

1. *Explain:* Why does averaging many deep trees reduce error?
2. *Do:* Compare one deep tree with 300 trees on the same split.

#### Boosting `Core`

- [ ] Gradient boosting
- [ ] Fitting residuals stage by stage
- [ ] Learning rate and number of trees
- [ ] XGBoost
- [ ] LightGBM
- [ ] Leaf-wise vs level-wise growth
- [ ] Histogram binning
- [ ] Native missing-value and category handling
- [ ] Early stopping with a validation set
- [ ] CatBoost `Optional`
- [ ] Stacking and voting `Important`
- [ ] Monotonic constraints `Advanced`

**Validate yourself:**

1. *Explain:* How do bagging and boosting differ?
2. *Do:* Train LightGBM or scikit-learn's histogram gradient boosting with early stopping and report the chosen number of trees.

### 7. Unsupervised learning

*Use these to explore structure, compress data and find anomalies. Their results need interpretation, not just scores.*

#### Clustering and dimensionality reduction `Important`

- [ ] K-means
- [ ] Choosing k with elbow and silhouette
- [ ] Sensitivity to scaling and shape
- [ ] DBSCAN
- [ ] Density parameters and noise points
- [ ] Hierarchical clustering `Optional`
- [ ] PCA
- [ ] Explained variance
- [ ] t-SNE and UMAP for visualisation only
- [ ] Validating clusters with a downstream use

**Validate yourself:**

1. *Explain:* When does k-means fail while DBSCAN succeeds?
2. *Do:* Reduce a 30-feature dataset with PCA to keep 95% of the variance and report the number of components.

### 8. Evaluation

*A metric is a decision about which mistakes matter.*

#### Classification metrics `Core`

- [ ] Confusion matrix
- [ ] Accuracy
- [ ] Why accuracy fails with imbalance
- [ ] Precision
- [ ] Recall
- [ ] F1 score
- [ ] F-beta
- [ ] ROC
- [ ] AUC
- [ ] Precision-recall curves
- [ ] Average precision
- [ ] Threshold selection from costs
- [ ] Macro, micro and weighted averages
- [ ] Log loss
- [ ] Probability calibration `Important`
- [ ] Cohen's kappa `Optional`

**Validate yourself:**

1. *Explain:* Fraud is 0.5% of transactions. Why prefer a precision-recall curve to ROC?
2. *Do:* From TP = 40, FP = 10, FN = 20, TN = 930 compute accuracy, precision, recall and F1.

#### Regression metrics `Core`

- [ ] MAE
- [ ] MSE
- [ ] RMSE
- [ ] R-squared
- [ ] Choosing between MAE and RMSE
- [ ] Percentage errors and division by small values
- [ ] Quantile loss `Advanced`
- [ ] Residual analysis by segment
- [ ] Comparing with a naive forecast

**Validate yourself:**

1. *Explain:* RMSE is much larger than MAE. What does that tell you?
2. *Do:* For errors 1, 1, 1, 9 compute MAE and RMSE.

#### Model evaluation in practice `Core`

- [ ] Model evaluation plan
- [ ] Evaluating by segment
- [ ] Error analysis by reading examples
- [ ] Handling class imbalance: weights, resampling and thresholds
- [ ] Confidence intervals on metrics
- [ ] Offline vs online evaluation
- [ ] Explaining predictions with SHAP values `Important`
- [ ] Documenting a model (model cards)
- [ ] When to stop improving

**Validate yourself:**

1. *Explain:* Overall accuracy is 92% but 61% for new users. What do you do?
2. *Do:* Read 30 misclassified examples and group them by cause.

### 9. Classical ML and LLMs

*AI Engineers are expected to know when an LLM is the wrong tool.*

#### Choosing the approach `Core`

- [ ] Structured vs unstructured inputs
- [ ] Cost, latency and determinism compared
- [ ] Volume of labelled data
- [ ] Interpretability and regulation
- [ ] Using LLMs to label data or create features
- [ ] Using embeddings with a linear classifier
- [ ] Hybrid systems
- [ ] Migration from LLM prototype to a small model

**Validate yourself:**

1. *Explain:* You must classify 50 million support messages a month into 12 categories. LLM or classical?
2. *Apply:* Choose an approach for credit scoring on 40 numeric columns.

## Practical exercises

- Beat a majority-class baseline on a tabular dataset and explain how much of the gain comes from each feature group
- Plot learning curves for a high-bias and a high-variance model and prescribe a fix for each
- Tune a decision threshold from a cost matrix instead of using 0.5
- Build Project 03 (ML Prediction API) and Project 04 (Customer Churn Prediction)

## Assessments

- Multiple choice (19 questions): `assessments/mcq/04-machine-learning.md`
- Interview questions (10): `assessments/interview/04-machine-learning.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/04-machine-learning.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/04-machine-learning.md`

## Related projects

- Project 03 — Machine Learning Prediction API: Monthly Rent: `projects/03-ml-prediction-api/README.md`
- Project 04 — Customer Churn Prediction as a Business Decision: `projects/04-customer-churn/README.md`

## Completion criteria

- [ ] All 179 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 34 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can take a business question to a validated, explained and reproducible model, and say when a simple rule is better.
