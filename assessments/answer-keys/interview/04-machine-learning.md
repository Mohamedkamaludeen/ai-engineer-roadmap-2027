# Interview answers — Module 04: Machine Learning Fundamentals

## 1. Explain the bias-variance trade-off with a practical diagnosis.

**Short answer (what must be in the first 30 seconds):** Bias is error from a model too simple to capture the pattern. Variance is error from sensitivity to the particular training data. Learning curves tell you which one dominates.

**Detailed answer:** High training and validation error, close together, means bias: add features or capacity. Low training error with much higher validation error means variance: add data, regularise or simplify. Ensembles attack different parts: bagging reduces variance and boosting reduces bias. Also measure irreducible error through label noise or human performance.

**Be ready for:** What does a learning curve look like in each case? Does more data always help? How do large neural networks complicate the classical picture?

## 2. Precision or recall: how do you decide?

**Short answer (what must be in the first 30 seconds):** Decide from the cost of each error and the capacity to act on alerts.

**Detailed answer:** Precision answers "when we flag something, how often are we right?" Recall answers "how much of what matters did we catch?" Screening, safety and fraud with cheap review favour recall. Automatic account blocking favours precision. Usually one becomes a constraint (recall ≥ 95%) and the other is optimised. F1 hides this decision because it assumes equal weight.

**Be ready for:** When is F1 a poor choice? How does prevalence change precision? How would you set the threshold?

## 3. How do you make sure that an offline evaluation predicts production performance?

**Short answer (what must be in the first 30 seconds):** Make the split, features and population match production, prevent leakage, evaluate by segment, and confirm with an online test.

**Detailed answer:** Time-based or group-based splits copy the real prediction situation. Feature code must be shared between training and serving. Check that evaluation data includes the same mix of users and the same missingness. Then run the model in shadow mode to compare score distributions before exposing users, followed by an A/B test on the business metric.

**Be ready for:** What is training-serving skew? What if online and offline disagree? How long should shadow mode run?

## 4. Compare random forests and gradient boosting.

**Short answer (what must be in the first 30 seconds):** Forests average independent deep trees and are robust with little tuning. Boosting adds shallow trees sequentially and is usually more accurate but needs care.

**Detailed answer:** Forests train in parallel and rarely overfit by adding trees. Boosting depends on learning rate, depth and number of trees, and needs early stopping. On tabular data, boosting libraries usually win by a small margin, handle missing values natively and are compact to serve. I start with logistic regression, then boosting, and keep a forest when stability matters more than the last percent.

**Be ready for:** How does early stopping work? What happens with noisy labels? How would you explain a single prediction?

## 5. How do you tune hyperparameters responsibly on a limited budget?

**Short answer (what must be in the first 30 seconds):** Start from a baseline, tune the few that matter with random or Bayesian search on log scales, use cross-validation, and keep a locked test set.

**Detailed answer:** Agree the budget and the minimum improvement worth having in advance. Use pruning to stop weak trials early. Look at the spread between folds: if the top ten configurations are within noise, choose the simplest or fastest. Record every trial so the search can be audited and repeated.

**Be ready for:** Which parameters matter most in boosting? What is nested cross-validation for? How do you avoid overfitting the validation set?

## 6. How do you handle a dataset with 1% positive examples?

**Short answer (what must be in the first 30 seconds):** Choose suitable metrics first, then consider class weights and threshold tuning before resampling, and evaluate at the true prevalence.

**Detailed answer:** Imbalance is often not a problem by itself; using accuracy and a 0.5 threshold is. Class weights change the trade-off without altering the data. Oversampling must be applied only inside training folds, and it distorts probabilities, so recalibrate if they are used. More positive examples, even through targeted labelling, usually help more than any algorithmic trick.

**Be ready for:** What does oversampling before splitting cause? How does weighting affect calibration? When is anomaly detection better?

## 7. What makes a good feature, and how do you decide to remove one?

**Short answer (what must be in the first 30 seconds):** Available at prediction time, stable, related to the outcome for a reason, and worth its cost. Remove it when it does not improve held-out results or is fragile.

**Detailed answer:** I generate features from domain hypotheses and check them for leakage, missingness and drift. Permutation importance or ablation on validation data shows whether they matter. A feature that needs another team's unreliable pipeline has a maintenance cost even if it adds a little accuracy.

**Be ready for:** How do correlated features affect importance? What is target encoding and its risk? How do you document a feature?

## 8. What is probability calibration, and when does it matter?

**Short answer (what must be in the first 30 seconds):** Predicted probabilities match observed frequencies. It matters when probabilities drive decisions, pricing or expected-value calculations.

**Detailed answer:** A model can rank perfectly and be badly calibrated. Reliability diagrams and the Brier score reveal it. Platt scaling or isotonic regression on held-out data can correct it. If only the ranking is used, calibration is less important. Calibration drifts when prevalence changes, so monitor it.

**Be ready for:** How does resampling affect calibration? Can you calibrate an LLM classifier? How much data does isotonic regression need?

## 9. When would you replace an LLM classifier with a classical model?

**Short answer (what must be in the first 30 seconds):** When volume, latency, cost, stability or audit needs dominate and enough labelled data exists or can be produced.

**Detailed answer:** The LLM is excellent for a fast start and for rare or changing categories. Once its outputs are checked by people, they become training data for a small model on embeddings. Serve the small model by default, send low-confidence cases to the LLM, and sample both for evaluation. Check the provider's terms on using outputs for training.

**Be ready for:** How do you choose the confidence threshold? What quality loss is acceptable? How do you add a new category later?

## 10. Explain the difference between classical ML engineering and LLM application engineering.

**Short answer (what must be in the first 30 seconds):** Classical ML trains a task-specific model on your data. LLM applications adapt a general pretrained model through prompts, retrieval, tools or fine-tuning.

**Detailed answer:** Classical work concentrates on features, labels, training and drift. LLM work concentrates on context construction, output validation, evaluation of open-ended text, security against injected instructions, and the cost and latency of inference. Both need versioned data, evaluation sets, monitoring and controlled release. A strong AI engineer combines them.

**Be ready for:** Where do they overlap? Which skills from software engineering transfer? Which failure modes are unique to each?
