# Interview answers — Module 03: Data Analysis and Data Engineering

## 1. Explain NumPy broadcasting and give an example where it hides a bug.

**Short answer (what must be in the first 30 seconds):** Arrays with compatible shapes are expanded virtually so that elementwise operations work. It hides bugs when an unintended shape happens to be compatible.

**Detailed answer:** Shapes are compared from the right; dimensions must match or one must be 1. Subtracting predictions of shape (n, 1) from targets of shape (n,) gives an (n, n) matrix, and the mean of its squares is a plausible but wrong loss. Assert shapes at function boundaries to catch it.

**Be ready for:** How do you add a per-row vector to a matrix? What does keepdims do? Does broadcasting copy memory?

## 2. How do you approach missing data?

**Short answer (what must be in the first 30 seconds):** Find out why it is missing, measure how much and for whom, then choose to keep, flag, impute or drop, and test the effect.

**Detailed answer:** Missing completely at random is rare. If absence depends on the unseen value or on a group, dropping rows biases the model. Simple imputation with a missingness flag is a strong baseline, and tree-based libraries can often handle missing values directly. Imputation parameters are learned from training data only and stored with the model so that serving applies the same values.

**Be ready for:** When is dropping acceptable? What if a feature is 95% missing? How do you handle a feature that becomes missing in production?

## 3. A join produced more rows than expected. Walk through your investigation.

**Short answer (what must be in the first 30 seconds):** Check key uniqueness on both sides, find duplicated keys, understand whether they are valid history or errors, then fix the grain before joining.

**Detailed answer:** State the grain of each table, meaning what one row represents. If the customer table holds one row per address, joining orders on customer_id multiplies rows. Either aggregate or select one row per key first, or change the output grain deliberately. Then add assertions for uniqueness and row counts to prevent regression.

**Be ready for:** How does a dtype mismatch on keys show up? What does an anti-join tell you? How would you do this in SQL?

## 4. What is a point-in-time correct feature and why is it hard?

**Short answer (what must be in the first 30 seconds):** A feature computed using only data known at the prediction moment. It is hard because operational tables store current state, not history.

**Detailed answer:** Training rows have different observation dates, so each needs the value valid on its own date. Updated rows, late events and backfilled corrections break this silently. Solutions include append-only event logs, validity intervals, as-of joins and, at larger scale, a feature store that serves the same definition offline and online.

**Be ready for:** How do you test for leakage of this kind? What is training-serving skew? What do you do with late data?

## 5. Design a daily pipeline that builds a training dataset from three source systems.

**Short answer (what must be in the first 30 seconds):** Land raw data unchanged, validate, transform into partitioned curated tables with idempotent tasks, publish a versioned snapshot, and monitor freshness and volume.

**Detailed answer:** Each task processes a date partition and overwrites it atomically, so retries and backfills are safe. Quality gates stand between layers: hard failures stop publication, while soft anomalies alert. The final step writes an immutable snapshot with a manifest that records the code version and source partitions. Consumers read only published snapshots, never half-written tables.

**Be ready for:** How do you handle one source arriving late? How do you backfill a year after a bug fix? When would you move to streaming?

## 6. How do you prevent data leakage?

**Short answer (what must be in the first 30 seconds):** Split first by the right unit, fit every learned transformation inside the training fold, respect time, and treat suspiciously good results as a bug.

**Detailed answer:** Leakage enters through features that encode the outcome, preprocessing fitted on all data, duplicates across splits, shared groups and time travel. Pipelines that bundle preprocessing with the model remove the second kind. For the others, review each feature with someone who knows the process that generated it, and inspect the most important feature first.

**Be ready for:** Which split would you use for recommendations? How can cross-validation leak? What is a "too good" result in your experience?

## 7. What data quality checks would you put in production for a model's input table?

**Short answer (what must be in the first 30 seconds):** Freshness, volume, schema, null rates, ranges, allowed categories and distribution shift against a reference, each with a severity and an owner.

**Detailed answer:** Too many strict checks create alert fatigue, so separate blocking checks (unique key, freshness, schema) from monitored signals (null rate, distribution). Thresholds come from history rather than guesses. Every alert links to the affected column, the size of the change and the upstream owner.

**Be ready for:** How do you set thresholds? What happens to rows that fail? How do data contracts help?

## 8. How would you version data for reproducible training?

**Short answer (what must be in the first 30 seconds):** Immutable snapshots identified by content or table version, referenced from the training run with the code commit and environment.

**Detailed answer:** Copying folders works for small data. Larger data uses table time travel or tools that store content-addressed files and keep small pointers in Git. The essential practice is that a training run records an exact dataset identifier and that the identifier can never point to different content. Deletion requests complicate immutability, so plan how to remove a person's data and how to mark affected snapshots.

**Be ready for:** How do you handle a legal deletion request? What is the cost of keeping every version? How do you compare two versions?

## 9. When would you move away from pandas, and to what?

**Short answer (what must be in the first 30 seconds):** When memory, speed or type-safety limits hurt. Try a columnar single-node engine first and a distributed one only when data does not fit.

**Detailed answer:** pandas is eager and largely single-threaded, and it often needs several times the dataset size in memory. Polars offers lazy, parallel execution; DuckDB runs SQL on files directly. Spark suits data or shuffles beyond one machine, at the price of cluster operations and harder debugging. Pushing aggregation into the existing warehouse is often the best option of all.

**Be ready for:** What does lazy evaluation make possible? What is the cost of rewriting? How would you benchmark fairly?

## 10. How do you present an analysis to a non-technical stakeholder?

**Short answer (what must be in the first 30 seconds):** Lead with the finding and its consequence, show one clear chart per point, and state uncertainty and limits in plain words.

**Detailed answer:** Stakeholders need a decision, not your process. Use titles that state conclusions, direct labels instead of legends, consistent units and a zero baseline for bars. Put methods and caveats in an appendix, but state any caveat that could change the decision up front.

**Be ready for:** How do you handle a finding that contradicts their belief? What if the data cannot answer the question? How do you show uncertainty simply?
