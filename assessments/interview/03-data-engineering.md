# Interview questions — Module 03: Data Analysis and Data Engineering

Answer aloud: first in about 30 seconds, then in depth. Continue with the follow-up questions and the scenario.

Expected answers: `assessments/answer-keys/interview/03-data-engineering.md`

## 1. Explain NumPy broadcasting and give an example where it hides a bug.

*Beginner · NumPy foundations*

**Follow-up questions**

- How do you add a per-row vector to a matrix?
- What does keepdims do?
- Does broadcasting copy memory?

**Scenario:** Training loss will not go below the variance of the target. Predictions are (n, 1) and targets are (n,). Explain.

## 2. How do you approach missing data?

*Beginner · Data cleaning*

**Follow-up questions**

- When is dropping acceptable?
- What if a feature is 95% missing?
- How do you handle a feature that becomes missing in production?

**Scenario:** A sensor reports −999 when offline and the model has learned that −999 predicts failures. Is that good or bad?

## 3. A join produced more rows than expected. Walk through your investigation.

*Intermediate · pandas core*

**Follow-up questions**

- How does a dtype mismatch on keys show up?
- What does an anti-join tell you?
- How would you do this in SQL?

**Scenario:** Revenue on a dashboard is 8% above the finance system. Describe how a join could cause this.

## 4. What is a point-in-time correct feature and why is it hard?

*Intermediate · SQL for machine learning*

**Follow-up questions**

- How do you test for leakage of this kind?
- What is training-serving skew?
- What do you do with late data?

**Scenario:** Offline AUC is 0.93 and online performance is close to random. List the time-related causes you would check.

## 5. Design a daily pipeline that builds a training dataset from three source systems.

*Intermediate · Pipelines and ETL*

**Follow-up questions**

- How do you handle one source arriving late?
- How do you backfill a year after a bug fix?
- When would you move to streaming?

**Scenario:** One source is six hours late and the model retraining job starts in ten minutes. What should the system do automatically?

## 6. How do you prevent data leakage?

*Intermediate · Data quality, versioning and datasets*

**Follow-up questions**

- Which split would you use for recommendations?
- How can cross-validation leak?
- What is a "too good" result in your experience?

**Scenario:** One feature has 80% of the importance and AUC is 0.99. What do you do next?

## 7. What data quality checks would you put in production for a model's input table?

*Intermediate · Data quality, versioning and datasets*

**Follow-up questions**

- How do you set thresholds?
- What happens to rows that fail?
- How do data contracts help?

**Scenario:** A partner changes currency codes from "EUR" to "eur". Which check catches this, and what is the blast radius without it?

## 8. How would you version data for reproducible training?

*Advanced · Data quality, versioning and datasets*

**Follow-up questions**

- How do you handle a legal deletion request?
- What is the cost of keeping every version?
- How do you compare two versions?

**Scenario:** An auditor asks which data trained the model that was live last March. Describe the steps and what must already be in place.

## 9. When would you move away from pandas, and to what?

*Advanced · pandas core*

**Follow-up questions**

- What does lazy evaluation make possible?
- What is the cost of rewriting?
- How would you benchmark fairly?

**Scenario:** A 6 GB CSV crashes a 16 GB laptop in pandas. Give three solutions in order of effort.

## 10. How do you present an analysis to a non-technical stakeholder?

*Beginner · Exploration and visualisation*

**Follow-up questions**

- How do you handle a finding that contradicts their belief?
- What if the data cannot answer the question?
- How do you show uncertainty simply?

**Scenario:** Your analysis shows that a popular campaign had no measurable effect. How do you structure the first three minutes?
