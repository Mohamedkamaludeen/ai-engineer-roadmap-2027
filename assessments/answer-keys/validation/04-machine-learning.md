# Validation answers — Module 04: Machine Learning Fundamentals

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. What machine learning is

### Landscape and problem types

1. *Explain:* When should you not use machine learning?

   **Expected:** When a simple rule solves the problem, when there is no data reflecting the decision, when errors are unacceptable without recourse, or when the decision must be fully explainable by fixed logic.

2. *Apply:* Classify these tasks: predict delivery minutes, group customers without labels, flag spam, learn to play a game by trial.

   **Expected:** Regression, clustering, binary classification, reinforcement learning.

### Framing a problem

1. *Explain:* "Predict churn" is not yet a learning problem. What is missing?

   **Expected:** The unit (customer-month), what counts as churn (for example no renewal within 30 days), the prediction moment, the action that follows and the cost of each error type.

2. *Do:* Write a one-paragraph problem frame for predicting late deliveries.

   **Expected:** It names the row, target definition, when the prediction is made, features known then, the metric, the baseline and the action.

## 2. The modelling workflow

### Training, validation and testing

1. *Explain:* Why is cross-validation better than one validation split on small datasets?

   **Expected:** Every example is used for validation once, so the estimate is less dependent on a lucky split and you see its variance across folds.

2. *Do:* Run 5-fold cross-validation on a classifier and report mean and standard deviation.

   **Expected:** For example `cross_val_score(model, X, y, cv=5, scoring="f1")` reported as 0.81 ± 0.03.

### scikit-learn as a framework

1. *Explain:* Why must preprocessing be inside the pipeline passed to cross-validation?

   **Expected:** It is then refitted on each training fold only. Fitting it once on all data lets validation rows influence the statistics.

2. *Do:* Build a pipeline that scales numeric columns, one-hot encodes categories and fits logistic regression.

   **Expected:** A ColumnTransformer inside a Pipeline accepts a raw DataFrame in both fit and predict.

## 3. Features and preprocessing

### Preprocessing

1. *Explain:* Which of these need scaled inputs: logistic regression with regularisation, random forest, k-nearest neighbours?

   **Expected:** Logistic regression and k-nearest neighbours do. Tree-based models split on order, so monotonic scaling does not change them.

2. *Do:* Configure one-hot encoding to survive a category never seen in training.

   **Expected:** `OneHotEncoder(handle_unknown="ignore")` gives all zeros for the new category.

### Feature engineering and selection

1. *Explain:* Why can adding many weak features hurt a model?

   **Expected:** Each one is an opportunity to fit noise, especially with few rows, and each adds cost, latency and another input that can break or drift in production.

2. *Do:* Encode hour of day so that 23:00 and 00:00 are close.

   **Expected:** Use sin(2πh/24) and cos(2πh/24).

## 4. Generalisation

### Bias, variance and regularization

1. *Explain:* Training score is 0.99 and validation is 0.72. Name the problem and three fixes.

   **Expected:** High variance (overfitting). Regularise or simplify the model, get more data, and remove leaky or noisy features.

2. *Do:* Plot validation score against tree depth from 1 to 20 and choose a depth.

   **Expected:** Training score keeps rising while validation peaks and falls. Choose the peak or the simplest depth within one standard error.

### Hyperparameters and model selection

1. *Explain:* Why does random search often beat grid search for the same budget?

   **Expected:** Usually only a few hyperparameters matter. Random search tries a new value of each important one in every trial, while a grid repeats them.

2. *Do:* Run a 30-trial random search over a gradient boosting model and report the three best configurations.

   **Expected:** The report has mean scores with spread and shows whether the differences are meaningful.

## 5. Linear models and neighbours

### Linear and logistic regression

1. *Explain:* In a logistic regression, a standardised feature has coefficient 0.7. What does it mean?

   **Expected:** One standard deviation increase multiplies the odds of the positive class by e^0.7, about 2.0, holding other features fixed.

2. *Do:* Fit ridge regression with three regularisation strengths and show the coefficients shrinking.

   **Expected:** Larger alpha gives smaller absolute coefficients and, beyond a point, a worse validation score.

### Margin, distance and probabilistic models

1. *Explain:* Why can Naive Bayes classify text well although its independence assumption is false?

   **Expected:** Classification needs only the right class to have the highest score. Correlated words distort the probabilities more than the ranking, so predictions are good while probabilities are overconfident.

2. *Do:* Classify with k = 1 and k = 50 on noisy data and compare the train and test scores.

   **Expected:** k = 1 has perfect training accuracy and worse test accuracy. k = 50 is smoother and may underfit.

## 6. Trees and ensembles

### Decision trees and forests

1. *Explain:* Why does averaging many deep trees reduce error?

   **Expected:** Each deep tree has low bias and high variance. Bootstrap samples and random feature subsets make their errors less correlated, so averaging cancels much of the variance.

2. *Do:* Compare one deep tree with 300 trees on the same split.

   **Expected:** The forest scores higher on validation although both fit the training data almost perfectly.

### Boosting

1. *Explain:* How do bagging and boosting differ?

   **Expected:** Bagging trains models independently and averages them to cut variance. Boosting trains sequentially, each model correcting the previous errors, which cuts bias but can overfit.

2. *Do:* Train LightGBM or scikit-learn's histogram gradient boosting with early stopping and report the chosen number of trees.

   **Expected:** Training stops after the validation score fails to improve for the set number of rounds.

## 7. Unsupervised learning

### Clustering and dimensionality reduction

1. *Explain:* When does k-means fail while DBSCAN succeeds?

   **Expected:** With non-spherical shapes or noise. K-means assumes compact, similarly sized groups and assigns every point, whereas DBSCAN follows density and can label noise.

2. *Do:* Reduce a 30-feature dataset with PCA to keep 95% of the variance and report the number of components.

   **Expected:** Standardise first, then `PCA(n_components=0.95)` and read `n_components_`.

## 8. Evaluation

### Classification metrics

1. *Explain:* Fraud is 0.5% of transactions. Why prefer a precision-recall curve to ROC?

   **Expected:** ROC's false positive rate divides by a huge number of negatives, so many false alerts look negligible. Precision shows directly how many alerts are real.

2. *Do:* From TP = 40, FP = 10, FN = 20, TN = 930 compute accuracy, precision, recall and F1.

   **Expected:** 0.97, 0.80, 0.667 and 0.727.

### Regression metrics

1. *Explain:* RMSE is much larger than MAE. What does that tell you?

   **Expected:** A few errors are very large, because squaring weights them heavily. Look at those cases first.

2. *Do:* For errors 1, 1, 1, 9 compute MAE and RMSE.

   **Expected:** MAE 3; RMSE √(84/4) = 4.58.

### Model evaluation in practice

1. *Explain:* Overall accuracy is 92% but 61% for new users. What do you do?

   **Expected:** Report it, since the average hides a failing segment. Check the number and quality of examples there, add features available for new users, or route them to a fallback.

2. *Do:* Read 30 misclassified examples and group them by cause.

   **Expected:** You produce a small table of causes with counts, and the largest cause defines the next experiment.

## 9. Classical ML and LLMs

### Choosing the approach

1. *Explain:* You must classify 50 million support messages a month into 12 categories. LLM or classical?

   **Expected:** Use an LLM to prototype and label a sample, then train a small classifier on embeddings or TF-IDF. At this volume cost, latency and stability favour the small model, with the LLM as fallback for uncertain cases.

2. *Apply:* Choose an approach for credit scoring on 40 numeric columns.

   **Expected:** Gradient boosting or logistic regression. The data is tabular, decisions need explanation and audit, and LLMs add cost without benefit.
