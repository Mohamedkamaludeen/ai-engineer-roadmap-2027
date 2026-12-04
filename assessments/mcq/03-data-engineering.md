# Multiple choice — Module 03: Data Analysis and Data Engineering

19 questions. Suggested passing score: 80%. Questions with several correct answers say so; they count only if all correct options and no wrong ones are chosen.

Answers and explanations: `assessments/answer-keys/mcq/03-data-engineering.md`. The module exam in `index.html` selects and orders questions randomly.

## Question 1

*Beginner · NumPy foundations*

An array a has shape (4, 3). Which array broadcasts with it?

- **A.** An array of shape (3, 4)
- **B.** An array of shape (4,)
- **C.** An array of shape (3,)
- **D.** An array of shape (2, 3)

## Question 2

*Intermediate · NumPy foundations*

What is printed?
```py
import numpy as np
a = np.arange(5)
b = a[1:4]
b[0] = 99
c = a[a > 3]
c[0] = -1
print(a)
```

- **A.** [ 0 99  2  3  4]
- **B.** [0 1 2 3 4]
- **C.** [ 0 99  2  3 -1]
- **D.** [ 0 -1  2  3  4]

## Question 3

*Intermediate · NumPy foundations*

Counts stored in an int8 array start showing negative totals. Why?

- **A.** The array was created from a generator
- **B.** Fixed-width integers wrap around when they exceed 127
- **C.** NumPy integer arrays reserve negative values to mark missing entries after a sum
- **D.** int8 stores only odd numbers correctly

## Question 4

*Beginner · pandas core*

Adding two Series with indexes ["a","b"] and ["b","c"] gives NaN for "a" and "c". Why?

- **A.** NaN marks rows that were modified
- **B.** The two Series were created separately, so pandas cannot match their rows by position
- **C.** pandas aligns by index label and those labels exist on one side only
- **D.** pandas can only add Series of equal values

## Question 5

*Intermediate · pandas core*

orders has 10,000 rows. After orders.merge(customers, on="customer_id", how="left") there are 10,740 rows. What is the safest response?

- **A.** Investigate duplicate customer_id values and add validate="many_to_one"
- **B.** Accept it, because a left join adds one row for every customer that has no orders
- **C.** Drop duplicates from the result and continue
- **D.** Switch to an inner join

## Question 6

*Beginner · pandas core*

You need each transaction's amount minus its customer's average amount, keeping one row per transaction. Which call fits?

- **A.** df.pivot_table(index="customer", values="amount")
- **B.** df["amount"] - df.groupby("customer")["amount"].transform("mean")
- **C.** df.groupby("customer")["amount"].agg("mean")
- **D.** df["amount"].mean() - df["amount"]

## Question 7

*Advanced · pandas core*

A 10-million-row DataFrame uses df.apply(f, axis=1) and takes 20 minutes. What should you try first?

- **A.** Convert the frame to strings before applying
- **B.** Split the frame into two halves and apply twice
- **C.** Express f with vectorised column operations or np.select
- **D.** Run the same apply in several threads so that all CPU cores work on the rows

## Question 8

*Intermediate · Data cleaning*

Income is missing for 30% of loan applicants, mostly self-employed people. Which approach is most defensible?

- **A.** Drop these rows so that the data is clean
- **B.** Fill with zero
- **C.** Impute using training data only, add a "was missing" flag, and compare error by group
- **D.** Fill with the mean of the full dataset before splitting, so that every split receives exactly the same value

## Question 9

*Beginner · Exploration and visualisation*

Which chart best shows whether a numeric feature is skewed?

- **A.** A line chart of values by row number
- **B.** A pie chart
- **C.** A single bar showing the mean
- **D.** A histogram

## Question 10

*Intermediate · Exploration and visualisation*

A bar chart shows accuracy of 91% and 92% with the axis starting at 90%. What is the problem?

- **A.** Bar length encodes value, so the cut axis makes one bar look twice as tall
- **B.** Accuracy must always be shown as a pie chart
- **C.** There is no problem, because the axis is labelled and readers can calculate the real difference
- **D.** The chart needs three-dimensional bars

## Question 11

*Intermediate · SQL for machine learning*

Which SQL returns the most recent order for every customer, including all its columns?

- **A.** SELECT customer_id, MAX(created_at), amount, status FROM orders GROUP BY customer_id ORDER BY MAX(created_at) DESC
- **B.** SELECT DISTINCT customer_id FROM orders ORDER BY created_at DESC
- **C.** SELECT * FROM orders ORDER BY created_at DESC LIMIT 1
- **D.** A CTE with ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC), filtered to 1

## Question 12

*Advanced · SQL for machine learning*

You predict churn as of the first day of each month. Which feature leaks?

- **A.** Number of support tickets in the same calendar month as the prediction
- **B.** Months since signup
- **C.** Plan type valid on the last day of the previous month
- **D.** Orders in the 90 days before the first of the month

## Question 13

*Beginner · Pipelines and ETL*

What distinguishes ELT from ETL?

- **A.** ETL can only process streaming data
- **B.** ELT needs no storage for raw data
- **C.** ELT loads raw data into the warehouse first and transforms it there
- **D.** ELT extracts and loads data without transforming it, so analysts work only with raw tables

## Question 14

*Intermediate · Pipelines and ETL*

A daily job appends to a table. The scheduler retries it after a timeout and the table now has duplicate rows. Which design prevents this?

- **A.** Add SELECT DISTINCT to every downstream query so that duplicate rows never reach the dashboards
- **B.** Disable retries in the scheduler
- **C.** Run the job more often with smaller batches
- **D.** Write to a partition for the run date and replace that partition atomically

## Question 15

*Advanced · Pipelines and ETL*

You have 40 GB of Parquet on one machine with 64 GB of memory and need daily aggregations. Which tool is the most proportionate?

- **A.** A vector database
- **B.** Loading everything with pandas.read_csv
- **C.** A 20-node Spark cluster, because distributed engines are always faster on Parquet
- **D.** A single-node columnar engine such as DuckDB or Polars

## Question 16

*Intermediate · Data quality, versioning and datasets*

All columns pass schema validation, yet the model degrades. Which check would most likely have caught the problem?

- **A.** A check that column names are lower case
- **B.** A stricter primary key constraint that rejects rows with repeated or missing identifiers
- **C.** A check that the file extension is .parquet
- **D.** A distribution check comparing each column with a reference period

## Question 17

*Beginner · Data quality, versioning and datasets*

Which set must you use only once, at the end, to estimate generalisation?

- **A.** The test set
- **B.** The raw dataset before cleaning
- **C.** The validation set
- **D.** The training set

## Question 18

*Advanced · Data quality, versioning and datasets*

A medical dataset has 12 images per patient. Random splitting gives 97% accuracy, but a new hospital gets 71%. What is the most likely data issue?

- **A.** Stratifying on the label made the class balance in the test set differ from real hospitals
- **B.** The images were stored as float32
- **C.** Images of the same patient were in both train and test
- **D.** The test set was too large

## Question 19

*Intermediate · Data quality, versioning and datasets*

Which steps must be fitted on the training split only? (Select all that apply)

- **A.** Converting a column name to lower case
- **B.** Building a vocabulary or target encoding
- **C.** Parsing ISO date strings into datetimes
- **D.** Computing the mean and standard deviation for scaling
