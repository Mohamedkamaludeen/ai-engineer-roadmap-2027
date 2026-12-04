# Answer key — Module 04: Machine Learning Fundamentals

## Question 1: B

*A language model is pretrained by predicting the next token of raw text. Which type of learning is this?*

The distinction explains how models can use web-scale data: every position in a text provides a free label.

- **A** is wrong. No agent receives rewards for actions at this stage.
- **B** is correct. The labels come from the data itself, so no human annotation is needed.
- **C** is wrong. No person labels each example.
- **D** is wrong. There is a prediction target, the next token.

## Question 2: A

*Which problem is least suitable for machine learning?*

If you can write the rule and it is stable, write the rule.

- **A** is correct. The rule is known, exact and must be auditable.
- **B** is wrong. No simple rule captures preferences.
- **C** is wrong. The patterns are complex and change over time.
- **D** is wrong. Patterns exist in data and approximate answers are useful.

## Question 3: B

*You call StandardScaler().fit_transform(X) on all data and then run cross_val_score on a classifier. What is wrong?*

The bias is often small for scaling but can be huge for target encoding, feature selection or oversampling. A Pipeline avoids all of them.

- **A** is wrong. The labels are untouched.
- **B** is correct. The scaler must be fitted on each training fold only.
- **C** is wrong. Scaling does not change the number of features.
- **D** is wrong. No such requirement exists.

## Question 4: B

*You forecast weekly demand. Which validation scheme is appropriate?*

The split must reproduce the relationship between training time and prediction time.

- **A** is wrong. It leaks neighbouring future weeks.
- **B** is correct. It copies how the model will be used.
- **C** is wrong. Training folds would contain weeks after the validation weeks.
- **D** is wrong. It measures memorisation.

## Question 5: A

*Which model's predictions do not change when a feature is multiplied by 1,000?*

Scaling matters for distance-based, gradient-based and penalised models, not for axis-aligned splits.

- **A** is correct. Splits depend only on the order of values.
- **B** is wrong. Distances would be dominated by the rescaled feature.
- **C** is wrong. The penalty acts on coefficient size, which depends on scale.
- **D** is wrong. The kernel is based on distances.

## Question 6: D

*A product category appears for the first time in production and the service returns 500. Which training-time choice avoids this?*

Log the rate of unknown categories too. A rising rate is an early sign of drift.

- **A** is wrong. This loses signal to avoid an engineering problem.
- **B** is wrong. It produces different columns depending on the request's values.
- **C** is wrong. It raises an error on unseen labels and is meant for targets.
- **D** is correct. Unknown categories become all zeros.

## Question 7: A

*Training error is 18% and validation error is 19%, while people achieve 3%. What should you try?*

Read two gaps: human to training error is bias, and training to validation error is variance.

- **A** is correct. Both errors are high and close, which indicates underfitting.
- **B** is wrong. It reduces fitting even more.
- **C** is wrong. It would increase bias further.
- **D** is wrong. The small gap suggests more data will not help much.

## Question 8: A

*What is a typical effect of L1 regularisation compared with L2?*

L1 acts as feature selection, though among correlated features it picks one rather arbitrarily. Elastic net stabilises the choice.

- **A** is correct. The L1 penalty has corners that push weights to zero.
- **B** is wrong. It reduces the risk without removing it.
- **C** is wrong. They shrink.
- **D** is wrong. Neither penalty does this.

## Question 9: A

*After 400 tuning trials on one validation set, the best score is 0.91, but the untouched test set gives 0.86. What happened?*

Keep a locked test set, limit trials, prefer simpler configurations within noise, and use nested cross-validation when you need an unbiased estimate.

- **A** is correct. Taking the maximum of many noisy scores is optimistic.
- **B** is wrong. This gap is expected without any corruption.
- **C** is wrong. It reduces noise but selection bias remains.
- **D** is wrong. Underfitting would show in both scores.

## Question 10: B

*What does logistic regression output before any threshold is applied?*

Separating the probability from the decision lets you choose the threshold from business costs.

- **A** is wrong. The linear score is related to it, but the output is a probability.
- **B** is correct. The linear part gives log-odds and the sigmoid maps it to 0–1.
- **C** is wrong. The unbounded score is the log-odds, which has a clear meaning.
- **D** is wrong. Labels come from applying a threshold.

## Question 11: B

*Two nearly identical features are used in an unregularised linear regression. What is the main consequence?*

Use ridge, drop one feature or combine them before telling anyone what "drives" the outcome.

- **A** is wrong. Predictions within the data range are often unaffected.
- **B** is correct. Many combinations of the two give the same fit.
- **C** is wrong. It fails only with exact collinearity in a direct inverse.
- **D** is wrong. There is no such link.

## Question 12: A

*Why does a random forest use a random subset of features at each split?*

The variance of an average depends on the correlation between its members.

- **A** is correct. Without it, one strong feature dominates every tree.
- **B** is wrong. Out-of-bag estimates help, but this is not the reason.
- **C** is wrong. Usage still depends on how useful each is.
- **D** is wrong. Individual trees usually become slightly worse.

## Question 13: A

*In gradient boosting you halve the learning rate. What should you normally change with it?*

Lower rates with more trees usually generalise slightly better at higher training cost.

- **A** is correct. Each tree contributes less, so more are needed.
- **B** is wrong. This would underfit.
- **C** is wrong. It is needed for early stopping.
- **D** is wrong. Depth can be tuned, but it does not replace the missing steps.

## Question 14: C

*Impurity-based importance ranks a random customer id column first. Why?*

Use permutation importance on held-out data, and remove identifiers from the feature set.

- **A** is wrong. New customers have new ids, so this cannot generalise.
- **B** is wrong. They can.
- **C** is correct. Impurity importance is computed on training data and biased towards them.
- **D** is wrong. It is computed on training splits.

## Question 15: A

*Customers are described by age (18–90) and annual spend (0–50,000). K-means without scaling mostly separates by spend. Why?*

Standardise first, then check whether clusters are stable across seeds and useful for an actual decision.

- **A** is correct. A spend difference of 1,000 outweighs any age difference.
- **B** is wrong. It is valid once scaled.
- **C** is wrong. It requires numeric data.
- **D** is wrong. All columns enter the distance.

## Question 16: D

*A disease screening test must miss as few sick people as possible. Which metric should be prioritised?*

Set a minimum recall, then maximise precision subject to it, and state the follow-up cost of false positives.

- **A** is wrong. It measures how many alerts are right and tolerates missed cases.
- **B** is wrong. With rare disease it is high even if every case is missed.
- **C** is wrong. It measures how well healthy people are cleared.
- **D** is correct. It is the share of sick people that the test finds.

## Question 17: B

*A false negative costs 200 and a false positive costs 10. Probabilities are calibrated. Which threshold minimises expected cost?*

threshold = cost_FP / (cost_FP + cost_FN). If probabilities are not calibrated, search the threshold on validation data instead.

- **A** is wrong. This would be right if false positives were the expensive error.
- **B** is correct. Act when p·200 > (1 − p)·10, so p > 10/210.
- **C** is wrong. Costs and calibrated probabilities are enough.
- **D** is wrong. It is optimal only when both errors cost the same.

## Question 18: C

*Model A has AUC 0.91 and B has 0.89. At the operating point where you can review 200 alerts a day, B finds more true cases. Which do you ship?*

Define the metric from how the model will be used, such as recall at 200 alerts per day.

- **A** is wrong. An ensemble may help but must be evaluated too.
- **B** is wrong. AUC averages over thresholds you will never use.
- **C** is correct. AUC averages over thresholds you will never use.
- **D** is wrong. There is no contradiction; curves can cross.

## Question 19: B

*You have 40 clean numeric columns and 300,000 labelled rows. Which starting point is the most reasonable?*

Use LLMs where inputs are unstructured language. Use the simplest adequate model elsewhere.

- **A** is wrong. Cost and data needs are out of proportion.
- **B** is correct. This is the standard strong approach for tabular data.
- **C** is wrong. You have labels, so use them.
- **D** is wrong. It is slow, costly, hard to audit and usually less accurate here.
