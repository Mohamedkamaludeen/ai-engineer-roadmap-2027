# Validation answers — Module 03: Data Analysis and Data Engineering

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. NumPy foundations

### Arrays and dtypes

1. *Explain:* Why is summing a NumPy array of a million floats far faster than summing a list?

   **Expected:** Values sit contiguously in one typed buffer and the loop runs in compiled, often vectorised code. A list holds pointers to separate objects that the interpreter must unbox one by one.

2. *Do:* Compute the memory of a (1_000_000, 768) float32 array and check with nbytes.

   **Expected:** 1,000,000 × 768 × 4 = 3,072,000,000 bytes, about 2.86 GiB.

### Indexing, views and broadcasting

1. *Explain:* State the broadcasting rule.

   **Expected:** Compare shapes from the right. Two dimensions are compatible if they are equal or one of them is 1; missing leading dimensions count as 1.

2. *Do:* Normalise each row of a (100, 8) matrix to unit length in one expression.

   **Expected:** `x / np.linalg.norm(x, axis=1, keepdims=True)`; without keepdims the shapes (100, 8) and (100,) do not broadcast.

3. *Do:* Modify a slice of an array and check whether the original changed. Repeat with a boolean mask selection.

   **Expected:** The slice is a view, so the original changes. Boolean indexing returns a copy, so it does not.

## 2. pandas core

### Series and DataFrames

1. *Explain:* Adding two Series with different indexes gives NaN in some rows. Why?

   **Expected:** pandas aligns by index label, not position. Labels present in only one Series have no partner, so the result is missing.

2. *Do:* Select rows where amount > 100 and keep only the columns id and amount.

   **Expected:** `df.loc[df["amount"] > 100, ["id", "amount"]]`.

### Loading and data types

1. *Explain:* Customer ids like "00123" load as 123. What happened and how do you prevent it?

   **Expected:** Type inference read them as integers. Pass `dtype={"customer_id": "string"}` when reading.

2. *Do:* Load a CSV with explicit dtypes and parse one date column, then verify with df.dtypes.

   **Expected:** Dtypes match the specification; the date column shows a datetime64 type.

### Filtering, grouping and aggregation

1. *Explain:* When do you use `groupby().transform` instead of `groupby().agg`?

   **Expected:** transform returns a result aligned to the original rows, for example to subtract a group mean. agg returns one row per group.

2. *Do:* For each category compute count, mean amount and max amount with readable column names.

   **Expected:** `df.groupby("category").agg(n=("amount", "size"), mean=("amount", "mean"), max=("amount", "max"))`.

### Merging and reshaping

1. *Explain:* After a left join your row count grew. What does that prove?

   **Expected:** The right table has duplicate keys for at least some rows, so matching left rows were repeated. Use `validate="many_to_one"` to fail fast.

2. *Do:* Find customers with no orders using a merge.

   **Expected:** `customers.merge(orders, on="id", how="left", indicator=True).query("_merge == 'left_only'")`.

## 3. Data cleaning

### Missing values and duplicates

1. *Explain:* Why can dropping all rows with missing income bias a credit model?

   **Expected:** Missingness is probably related to the outcome or group, for example self-employed applicants. Dropping them changes the population the model learns.

2. *Do:* Report missing percentage per column and drop duplicates keeping the latest record per customer.

   **Expected:** `df.isna().mean()`, then sort by timestamp and `drop_duplicates("customer_id", keep="last")`.

### Transformations and consistency

1. *Explain:* An order amount is 40 times the median. Do you remove it?

   **Expected:** Investigate first. It could be an error such as a wrong currency, or a genuine wholesale order. Correct errors, keep genuine values, and consider a robust method or a flag.

2. *Do:* Flag values outside 1.5 × IQR for [1, 2, 2, 3, 3, 4, 100].

   **Expected:** Q1 = 2, Q3 = 3.5, IQR = 1.5, so the upper fence is 5.75 and 100 is flagged.

## 4. Exploration and visualisation

### Exploratory analysis

1. *Explain:* What four questions do you ask first about a new dataset?

   **Expected:** What does one row represent, how was it collected, what time range does it cover, and what is missing or over-represented.

2. *Do:* Produce a one-page profile of a dataset with shape, types, missingness, ranges and three findings.

   **Expected:** Each finding includes a number, a chart or table, and its consequence for modelling.

### Data visualization with Matplotlib

1. *Explain:* When is a truncated y-axis misleading?

   **Expected:** On bar charts, because length encodes the value and cutting the base exaggerates differences. Line charts may use a narrower range if it is labelled clearly.

2. *Do:* Plot monthly revenue with labelled axes, units and a title that states the main finding.

   **Expected:** The title reads like a conclusion, for example "Revenue grew 18% after March", not "Revenue by month".

## 5. SQL for machine learning

### Analytical SQL

1. *Explain:* How does a window function differ from GROUP BY?

   **Expected:** GROUP BY collapses rows into one per group. A window function computes over related rows while keeping every row.

2. *Do:* Write SQL returning the latest order per customer.

   **Expected:** Number rows with `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC)` in a CTE and keep rows equal to 1.

### Point-in-time features

1. *Explain:* Why is joining the customer's current plan to last year's churn label a mistake?

   **Expected:** It uses information from after the prediction moment. The plan may have changed because of, or after, the churn. Join the value that was valid at the observation date.

2. *Do:* For each label row, compute orders in the 90 days before the observation date, excluding that date.

   **Expected:** The join condition includes `o.created_at < l.obs_date AND o.created_at >= l.obs_date - INTERVAL '90 days'`.

## 6. Pipelines and ETL

### Batch pipelines

1. *Explain:* What makes a pipeline task idempotent, and why does it matter?

   **Expected:** Running it again for the same input gives the same final state, for example by overwriting one partition rather than appending. Retries and backfills are then safe.

2. *Do:* Write a function that processes one day and can be run twice without duplicating rows.

   **Expected:** It replaces the output partition atomically, such as by writing to a temporary file and renaming it.

### Streaming and scale

1. *Explain:* When would you not use Spark?

   **Expected:** When the data fits on one machine. A columnar engine such as DuckDB or Polars handles tens of gigabytes faster, with far less operational cost.

2. *Apply:* Events arrive at least once and up to two hours late. How do you keep hourly counts correct?

   **Expected:** Deduplicate by event id, aggregate by event time, and recompute or amend hours within the two-hour lateness window.

## 7. Data quality, versioning and datasets

### Data quality

1. *Explain:* Why is a schema check not enough?

   **Expected:** Values can be valid types and still wrong, such as a price in cents instead of euros or 40% of countries suddenly null. Distribution and volume checks detect these.

2. *Do:* Write five checks for an orders table and decide the action for each failure.

   **Expected:** For example unique order_id (fail), amount ≥ 0 (quarantine), currency in an allowed set (quarantine), row count within 30% of the weekly median (warn), newest record under 24 hours old (fail).

### Data versioning and lineage

1. *Explain:* Which three versions do you need to reproduce a trained model?

   **Expected:** Code (including configuration), data snapshot, and environment (library versions and hardware-relevant settings). A fixed random seed helps but does not replace them.

2. *Do:* Write a manifest for a dataset folder with file names, sizes and SHA-256 hashes, then detect a modified file.

   **Expected:** Recomputing the manifest shows a changed hash for exactly that file.

### Dataset preparation and leakage

1. *Explain:* Name three kinds of leakage with one example each.

   **Expected:** Target leakage (a "refund issued" feature when predicting complaints). Preprocessing leakage (scaling with statistics from all rows). Group leakage (the same patient in train and test).

2. *Do:* Split a dataset of 500 customers with several rows each so that no customer appears in two splits.

   **Expected:** Split the customer ids, not the rows, then verify the intersections of id sets are empty.
