# Project 04 — Customer Churn Prediction as a Business Decision

| | |
|---|---|
| Skill level | Intermediate |
| Skills covered | Problem framing, leakage detection, imbalanced classification, cost-based decisions, explanation |
| Prerequisites | Modules 02 to 04 |
| Type | Substantial project |

## Real-world problem
A software company loses about one in six customers within a month. The customer team can call 300 customers per campaign. A call costs 8. It keeps 30% of the customers who really wanted to leave, and each saved customer is worth 240. Calling a loyal customer brings nothing. Which 300 customers should be called?

## Requirements
### Functional requirements
1. Write a problem frame: row, target, prediction moment, available data, action, cost of errors.
2. Examine each column of `data/customers_train.csv` and decide whether it can be known at the moment of prediction. Two columns are traps.
3. Compare a random order, a simple rule and at least two models.
4. Validate by time: the last month of the training data is the validation set.
5. Rank the customers in `data/customers_test.csv` and write `scores.csv` with `customer_id, churn_score`.
6. Calculate the value of the campaign for 100 to 1,000 calls and recommend a number.
7. Explain the model globally and for five single customers.
8. Describe a test that would prove that the calls work.

### Non-functional requirements
- One command repeats the complete analysis from raw data to `scores.csv`.
- The report is understandable for the head of customer care.

## Suggested architecture
```mermaid
flowchart LR
  D[monthly snapshots] --> A[column audit: known at prediction time?]
  A --> S[time-based split]
  S --> B[baselines] --> C[comparison by campaign value]
  S --> M[models] --> C
  C --> L[ranked list of 300]
  L --> E[experiment with control group]
```

## Suggested technology stack
pandas, scikit-learn, LightGBM or XGBoost (optional), SHAP (optional), Matplotlib, pytest.

## Folder structure
```text
churn/
├── src/churn/{audit,features,train,campaign}.py
├── reports/report.md
├── reports/column-audit.md
├── scores.csv
└── tests/
```

## Implementation steps
1. Write the problem frame before you open the data.
2. Create the column audit with the columns name, meaning, known at prediction time (yes or no), reason.
3. Train one model with all columns and one without the suspicious ones. Compare the validation scores and explain the difference.
4. Build a pipeline with scaling and encoding. Compare logistic regression with gradient boosting.
5. Write `campaign_value(labels, scores, calls)` and test it with a small example.
6. Draw the value against the number of calls.
7. Check the performance by plan and by length of the contract.
8. Write the report and the experiment design with a control group that is not called.

## Input examples
```text
customer_id,snapshot_month,tenure_months,plan,logins_30d,usage_trend,tickets_90d,late_payments_6m,seats,cancellation_call_minutes,exit_survey_sent,churned_next_month
C00012,2026-01,14,basic,3,-0.41,2,1,2,0,0,1
```

## Expected outputs
Measured on the 3,000 test customers with a churn rate of 16.4%:

| System | AUC | Churners among 300 calls | Campaign value |
|---|---|---|---|
| Random order | 0.484 | 46 | 912 |
| Rule: fewest logins first | 0.574 | 70 | 2,640 |
| Logistic regression | 0.730 | 130 | 6,960 |
| Gradient boosting | 0.725 | 129 | 6,888 |
| Gradient boosting **with the trap columns** | 0.559 | 74 | 2,928 |
| **Limits to pass** | **0.70** | | **5,916** |

## Test cases
| Input | Expected |
|---|---|
| 4 customers, 2 calls, both called ones leave | Value = 2 × 0.3 × 240 − 2 × 8 = 128 |
| No churners among the calls | Value = −(calls × 8) |
| Equal scores for all | The function gives a stable, documented order |

## Edge cases
- A validation AUC above 0.95 is a warning, not a success
- New customers with only one month of data
- The churn rate rises over the months

## Validation
```text
python validation/check.py scores.csv
```
The script shows AUC, hits and value beside the reference results and gives a hint if the result looks like leakage.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Framing and leakage audit | 30 | 3 | Both traps found and proven with numbers |
| Model and validation | 25 | 2 | Limits passed, time-based validation, fair comparison |
| Business decision | 25 | 2 | Value curve, recommended number of calls, assumptions stated |
| Communication and experiment design | 20 | 2 | Clear report and a control group |

## Stretch goals
- Predict who can be *persuaded* (uplift) instead of who will leave, and describe the data you need
- Calibrate the probabilities and choose the number of calls by expected value for each customer
- Monitor the model over simulated months and define a retraining rule

## Interview discussion points
- How did you recognise the leaking columns, and why does the test file contain zeros for them?
- Accuracy is above 83% if you predict "nobody leaves". Why is that useless?
- Logistic regression and boosting are equal. Which one do you choose and why?
- The team calls 300 customers and fewer leave. Does this prove the success of your model?

## Completion checklist
- [ ] Problem frame and column audit written
- [ ] Both trap columns identified with evidence
- [ ] Validation script passes
- [ ] Value curve and recommended number of calls in the report
- [ ] Experiment with control group described
