# Module 03 — Data Analysis and Data Engineering

Turn raw, messy data into trustworthy datasets: NumPy and pandas fluency, exploration and visualisation, analytical SQL, pipelines, quality checks, versioning and leakage-free splits.

**Stage:** Data & ML Engineer · **Milestone:** You can take an unfamiliar dataset, explain what is wrong with it, and produce a versioned, tested, leakage-free training set.

## Learning objectives

- Express computations on whole arrays and reason about shape, dtype, views and broadcasting
- Clean, join, aggregate and reshape tabular data in pandas without silent row loss or duplication
- Explore distributions, outliers and relationships, and communicate them with honest charts
- Write the analytical SQL that feature pipelines depend on, including window functions
- Design batch pipelines that are idempotent, observable and validated
- Version data and build train, validation and test sets that do not leak

## Prerequisites

- Module 01: collections, functions, files and virtual environments
- Module 02: descriptive statistics and basic probability
- Working knowledge of SQL SELECT, JOIN and GROUP BY

## What changes for a software engineer

**You can reuse:**

- Relational modelling, indexing and query plans transfer directly
- Idempotency, retries and observability from distributed systems are exactly what pipelines need
- CI habits apply to data: test the dataset as you test an API contract

**You need to extend:**

- A dataset can be valid by schema and still be wrong by distribution
- Time matters: a feature must only use information available at prediction time
- Correctness is statistical as well as logical, so you must look at the data, not only at types

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. NumPy foundations

*Every data and model library speaks arrays. Shape and dtype errors are the most common bugs you will meet.*

#### Arrays and dtypes `Core`

- [ ] NumPy purpose and contiguous memory
- [ ] ndarray vs Python list
- [ ] Creating arrays
- [ ] Shape, ndim and size
- [ ] dtypes and precision (float64, float32, int64, bool)
- [ ] Integer overflow in fixed-width types
- [ ] Memory footprint calculation
- [ ] Random generation with a seeded Generator
- [ ] Saving and loading `.npy` files `Important`

**Validate yourself:**

1. *Explain:* Why is summing a NumPy array of a million floats far faster than summing a list?
2. *Do:* Compute the memory of a (1_000_000, 768) float32 array and check with nbytes.

#### Indexing, views and broadcasting `Core`

- [ ] Basic slicing
- [ ] Boolean masks
- [ ] Integer (fancy) indexing
- [ ] Views vs copies
- [ ] Reshape and the -1 placeholder
- [ ] Adding axes with None
- [ ] Transposing axes
- [ ] Broadcasting rules
- [ ] Common broadcasting mistakes
- [ ] Axis argument in aggregations
- [ ] `keepdims`
- [ ] Stacking and concatenating
- [ ] Vectorised conditionals with `np.where`
- [ ] `einsum` `Advanced`

**Validate yourself:**

1. *Explain:* State the broadcasting rule.
2. *Do:* Normalise each row of a (100, 8) matrix to unit length in one expression.
3. *Do:* Modify a slice of an array and check whether the original changed. Repeat with a boolean mask selection.

### 2. pandas core

*pandas is the working surface for tabular data. Understanding index alignment prevents results that look right and are not.*

#### Series and DataFrames `Core`

- [ ] Pandas purpose and limits
- [ ] Series
- [ ] DataFrames
- [ ] The index and automatic alignment
- [ ] Creating frames from dicts, records and files
- [ ] `head`, `info`, `describe` and `value_counts`
- [ ] Selecting with `loc`
- [ ] Selecting with `iloc`
- [ ] Adding and dropping columns
- [ ] Copy-on-write behaviour
- [ ] Method chaining with `assign` and `pipe`
- [ ] Polars and DuckDB as alternatives `Important`

**Validate yourself:**

1. *Explain:* Adding two Series with different indexes gives NaN in some rows. Why?
2. *Do:* Select rows where amount > 100 and keep only the columns id and amount.

#### Loading and data types `Core`

- [ ] Data loading from CSV, JSON, Excel and SQL
- [ ] Explicit dtypes on read
- [ ] Parsing dates and time zones
- [ ] Data types: numeric, string, category, datetime, boolean
- [ ] Nullable dtypes
- [ ] Memory reduction with categories
- [ ] Parquet and column pruning
- [ ] Chunked reading for large files
- [ ] Identifiers must be strings (leading zeros)

**Validate yourself:**

1. *Explain:* Customer ids like "00123" load as 123. What happened and how do you prevent it?
2. *Do:* Load a CSV with explicit dtypes and parse one date column, then verify with df.dtypes.

#### Filtering, grouping and aggregation `Core`

- [ ] Filtering with boolean expressions
- [ ] `query` `Optional`
- [ ] Sorting
- [ ] Grouping
- [ ] Aggregation with named aggregations
- [ ] `transform` vs `agg`
- [ ] Group-wise ranking
- [ ] Rolling and expanding windows
- [ ] Resampling time series
- [ ] `apply` and why it is slow
- [ ] Handling missing groups with `dropna=False`

**Validate yourself:**

1. *Explain:* When do you use `groupby().transform` instead of `groupby().agg`?
2. *Do:* For each category compute count, mean amount and max amount with readable column names.

#### Merging and reshaping `Core`

- [ ] Merging
- [ ] Joining
- [ ] Inner, left, right, outer and anti joins
- [ ] Join keys and dtype mismatches
- [ ] Cardinality checks with `validate`
- [ ] The `indicator` column
- [ ] Row explosion from duplicate keys
- [ ] Concatenating
- [ ] Reshaping with pivot_table
- [ ] melt (wide to long)
- [ ] Stack and unstack `Important`
- [ ] As-of joins for time series `Important`

**Validate yourself:**

1. *Explain:* After a left join your row count grew. What does that prove?
2. *Do:* Find customers with no orders using a merge.

### 3. Data cleaning

*Cleaning is a series of decisions about meaning. Every decision should be explicit, testable and reversible.*

#### Missing values and duplicates `Core`

- [ ] Data cleaning workflow
- [ ] Missing values: NaN, None, empty strings and sentinel codes
- [ ] Missing at random vs not at random
- [ ] Deleting vs imputing
- [ ] Missingness as a feature
- [ ] Duplicate records
- [ ] Exact vs near duplicates
- [ ] Choosing which duplicate to keep
- [ ] Recording how many rows each step removed

**Validate yourself:**

1. *Explain:* Why can dropping all rows with missing income bias a credit model?
2. *Do:* Report missing percentage per column and drop duplicates keeping the latest record per customer.

#### Transformations and consistency `Core`

- [ ] Data transformations
- [ ] Standardising units and currencies
- [ ] Text normalisation for categories
- [ ] Date and time zone normalisation to UTC
- [ ] Parsing numbers with locale formats
- [ ] Outliers
- [ ] Detecting outliers with IQR and z-scores
- [ ] Error vs genuine extreme
- [ ] Clipping and winsorising
- [ ] Log transforms for skew
- [ ] Rare category grouping

**Validate yourself:**

1. *Explain:* An order amount is 40 times the median. Do you remove it?
2. *Do:* Flag values outside 1.5 × IQR for [1, 2, 2, 3, 3, 4, 100].

### 4. Exploration and visualisation

*Charts are how you find problems that summary statistics hide, and how you persuade others.*

#### Exploratory analysis `Core`

- [ ] Data distributions
- [ ] Histograms and bin choice
- [ ] Box plots and their limits
- [ ] Comparing groups
- [ ] Feature exploration against the target
- [ ] Correlation matrices
- [ ] Cardinality of categorical features
- [ ] Time trends and seasonality
- [ ] Class imbalance
- [ ] Writing down hypotheses before testing
- [ ] Documenting findings

**Validate yourself:**

1. *Explain:* What four questions do you ask first about a new dataset?
2. *Do:* Produce a one-page profile of a dataset with shape, types, missingness, ranges and three findings.

#### Data visualization with Matplotlib `Core`

- [ ] Data visualization principles
- [ ] Matplotlib figures and axes
- [ ] Line charts
- [ ] Bar charts
- [ ] Histograms
- [ ] Scatter plots and overplotting
- [ ] Subplots and shared axes
- [ ] Labels, units and titles that state the finding
- [ ] Log scales
- [ ] Colour that works for colour-blind readers
- [ ] Truncated axes and other misleading choices
- [ ] Saving figures from scripts
- [ ] Higher-level libraries such as Seaborn `Optional`

**Validate yourself:**

1. *Explain:* When is a truncated y-axis misleading?
2. *Do:* Plot monthly revenue with labelled axes, units and a title that states the main finding.

### 5. SQL for machine learning

*Features usually live in a warehouse. Push heavy joins and aggregations there instead of downloading everything.*

#### Analytical SQL `Core`

- [ ] SQL for ML overview
- [ ] Aggregations with CASE expressions
- [ ] Common table expressions
- [ ] Window functions: ROW_NUMBER, RANK, LAG, LEAD
- [ ] Running totals and moving averages
- [ ] Deduplicating with ROW_NUMBER
- [ ] Date truncation and time spines
- [ ] NULL semantics in joins and aggregates
- [ ] Anti-joins
- [ ] Approximate distinct counts `Optional`
- [ ] Reading a query plan
- [ ] Row stores vs column stores

**Validate yourself:**

1. *Explain:* How does a window function differ from GROUP BY?
2. *Do:* Write SQL returning the latest order per customer.

#### Point-in-time features `Important`

- [ ] Event time vs processing time
- [ ] Observation date and label window
- [ ] Feature windows that end before the observation date
- [ ] Point-in-time joins
- [ ] Late-arriving data
- [ ] Slowly changing dimensions
- [ ] Feature stores: what problem they solve `Advanced`

**Validate yourself:**

1. *Explain:* Why is joining the customer's current plan to last year's churn label a mistake?
2. *Do:* For each label row, compute orders in the 90 days before the observation date, excluding that date.

### 6. Pipelines and ETL

*A dataset you cannot rebuild is a dataset you cannot trust or debug.*

#### Batch pipelines `Core`

- [ ] Data pipelines
- [ ] ETL and ELT
- [ ] Directed acyclic graphs of tasks
- [ ] Orchestrators such as Airflow, Dagster or Prefect and what they provide
- [ ] Idempotent writes
- [ ] Partitioning by date
- [ ] Backfills
- [ ] Incremental vs full refresh
- [ ] Retries and partial failure
- [ ] Raw, cleaned and curated layers
- [ ] Schema evolution
- [ ] Dependency on upstream data freshness

**Validate yourself:**

1. *Explain:* What makes a pipeline task idempotent, and why does it matter?
2. *Do:* Write a function that processes one day and can be run twice without duplicating rows.

#### Streaming and scale `Important`

- [ ] Batch vs streaming
- [ ] Message queues as data sources
- [ ] At-least-once delivery and deduplication
- [ ] Windows and watermarks `Advanced`
- [ ] Distributed processing with Spark: when it is justified
- [ ] Data skew and shuffles `Advanced`
- [ ] File size and the small-files problem
- [ ] Object storage as a data lake
- [ ] Table formats such as Iceberg and Delta Lake `Advanced`

**Validate yourself:**

1. *Explain:* When would you not use Spark?
2. *Apply:* Events arrive at least once and up to two hours late. How do you keep hourly counts correct?

### 7. Data quality, versioning and datasets

*Model quality is bounded by dataset quality. These practices are the data equivalent of unit tests and Git.*

#### Data quality `Core`

- [ ] Data quality dimensions: completeness, validity, uniqueness, consistency, timeliness
- [ ] Schema validation
- [ ] Range and set constraints
- [ ] Referential checks
- [ ] Distribution checks against a reference
- [ ] Row-count and freshness checks
- [ ] Fail, quarantine or warn policies
- [ ] Data contracts with producers
- [ ] Tools such as Great Expectations or Pandera and what they automate `Important`
- [ ] Annotation quality and agreement between labellers

**Validate yourself:**

1. *Explain:* Why is a schema check not enough?
2. *Do:* Write five checks for an orders table and decide the action for each failure.

#### Data versioning and lineage `Important`

- [ ] Data versioning
- [ ] Immutable snapshots
- [ ] Content hashes and manifests
- [ ] Tools such as DVC, lakeFS or table time travel
- [ ] Linking model, code and data versions
- [ ] Data lineage
- [ ] Dataset documentation (datasheets)
- [ ] Licences and consent of source data
- [ ] Retention and deletion requests

**Validate yourself:**

1. *Explain:* Which three versions do you need to reproduce a trained model?
2. *Do:* Write a manifest for a dataset folder with file names, sizes and SHA-256 hashes, then detect a modified file.

#### Dataset preparation and leakage `Core`

- [ ] Dataset preparation
- [ ] Training and test data management
- [ ] Random vs stratified splits
- [ ] Group splits
- [ ] Time-based splits
- [ ] Validation set purpose
- [ ] Data leakage
- [ ] Target leakage
- [ ] Train-test contamination through preprocessing
- [ ] Duplicate leakage across splits
- [ ] Keeping a locked test set
- [ ] Sampling and class balance
- [ ] Synthetic data risks `Important`

**Validate yourself:**

1. *Explain:* Name three kinds of leakage with one example each.
2. *Do:* Split a dataset of 500 customers with several rows each so that no customer appears in two splits.

## Practical exercises

- Profile a public-style CSV: rows, dtypes, missingness, duplicates, ranges, and three surprises
- Rewrite a slow row-by-row pandas loop as vectorised operations and measure the speed-up
- Build a pipeline that can be re-run for any past date without creating duplicates
- Deliberately introduce leakage into a dataset, observe the inflated score, then remove it
- Build Project 02 (Exploratory Data Analysis)

## Assessments

- Multiple choice (19 questions): `assessments/mcq/03-data-engineering.md`
- Interview questions (10): `assessments/interview/03-data-engineering.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/03-data-engineering.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/03-data-engineering.md`

## Related projects

- Project 02 — Exploratory Data Analysis: Late Deliveries: `projects/02-data-analysis/README.md`

## Completion criteria

- [ ] All 175 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 35 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can take an unfamiliar dataset, explain what is wrong with it, and produce a versioned, tested, leakage-free training set.
