# Answer key — Module 03: Data Analysis and Data Engineering

## Question 1: C

*An array a has shape (4, 3). Which array broadcasts with it?*

Compare shapes from the last axis backward. To combine with a per-row vector of length 4, reshape it to (4, 1).

- **A** is wrong. Both axes mismatch.
- **B** is wrong. Aligned from the right, 4 is compared with 3 and fails.
- **C** is correct. Aligned from the right, 3 matches 3 and the missing dimension counts as 1.
- **D** is wrong. 2 and 4 are unequal and neither is 1.

## Question 2: A

*What is printed?*

When you need an independent slice, call .copy(). When you want to modify masked elements, assign through the mask: a[a > 3] = -1.

- **A** is correct. Slicing returns a view, so b changes a. Boolean indexing returns a copy, so c does not.
- **B** is wrong. This would need the slice to be a copy.
- **C** is wrong. The last element would change only if c were a view.
- **D** is wrong. The mask selection is a copy, so writing to c leaves a alone.

## Question 3: B

*Counts stored in an int8 array start showing negative totals. Why?*

Choose a dtype from the maximum value after aggregation, not from the individual values.

- **A** is wrong. The source does not affect the arithmetic.
- **B** is correct. NumPy integers do not grow the way Python ints do.
- **C** is wrong. Integer arrays have no missing-value marker.
- **D** is wrong. All integers from −128 to 127 are representable.

## Question 4: C

*Adding two Series with indexes ["a","b"] and ["b","c"] gives NaN for "a" and "c". Why?*

Alignment protects you from adding the wrong rows, but it surprises people who expect positional behaviour. Use .add(other, fill_value=0) when absence means zero.

- **A** is wrong. NaN means a missing value.
- **B** is wrong. pandas does not match by position in arithmetic; it matches by label.
- **C** is correct. Alignment is automatic in arithmetic.
- **D** is wrong. No such rule exists.

## Question 5: A

*orders has 10,000 rows. After orders.merge(customers, on="customer_id", how="left") there are 10,740 rows. What is the safest response?*

Row-count assertions around joins are the cheapest data tests with the highest value.

- **A** is correct. Growth in a left join proves duplicate keys on the right side.
- **B** is wrong. A left join keeps the left rows; customers without orders are not added.
- **C** is wrong. This hides the cause and may remove legitimate identical orders.
- **D** is wrong. An inner join also multiplies rows for duplicate keys.

## Question 6: B

*You need each transaction's amount minus its customer's average amount, keeping one row per transaction. Which call fits?*

The choice between agg and transform is a question about the shape of the output.

- **A** is wrong. This reshapes into one row per customer.
- **B** is correct. transform returns a value for every original row.
- **C** is wrong. This returns one row per customer.
- **D** is wrong. This uses the overall mean and the opposite sign.

## Question 7: C

*A 10-million-row DataFrame uses df.apply(f, axis=1) and takes 20 minutes. What should you try first?*

If the logic cannot be vectorised, consider grouping by distinct inputs, a columnar engine, or processes, in that order.

- **A** is wrong. This increases memory and slows comparisons.
- **B** is wrong. The total work is unchanged.
- **C** is correct. Column operations run in compiled code and avoid a Python call per row.
- **D** is wrong. The GIL keeps the Python function serial.

## Question 8: C

*Income is missing for 30% of loan applicants, mostly self-employed people. Which approach is most defensible?*

Missingness is information. Decide using the mechanism that produced it, not only the percentage.

- **A** is wrong. This removes a whole population from training.
- **B** is wrong. Zero is a real income value and creates an artificial cluster.
- **C** is correct. The flag keeps the information that the value was absent, and the group check exposes bias.
- **D** is wrong. It leaks test statistics into training and ignores why values are missing.

## Question 9: D

*Which chart best shows whether a numeric feature is skewed?*

Check several bin widths, since a poor choice can hide or invent structure. A log scale often reveals the form of skewed data.

- **A** is wrong. Row order is usually meaningless.
- **B** is wrong. It shows shares of a whole for a few categories.
- **C** is wrong. It hides the shape completely.
- **D** is correct. It shows the shape of the distribution directly.

## Question 10: A

*A bar chart shows accuracy of 91% and 92% with the axis starting at 90%. What is the problem?*

Start bars at zero, or use a dot plot with intervals when small differences matter.

- **A** is correct. A one-point difference appears as a doubling.
- **B** is wrong. Pies make comparisons harder.
- **C** is wrong. Readers perceive length before they read labels.
- **D** is wrong. 3D distorts lengths further.

## Question 11: D

*Which SQL returns the most recent order for every customer, including all its columns?*

The same pattern deduplicates any table. Add a tie-breaker column to the ordering so the result is deterministic.

- **A** is wrong. amount and status are not aggregated; most engines reject this or return arbitrary values.
- **B** is wrong. This returns only ids and cannot select one full row each.
- **C** is wrong. This returns one row for the whole table.
- **D** is correct. It ranks orders inside each customer and keeps the first.

## Question 12: A

*You predict churn as of the first day of each month. Which feature leaks?*

For each feature ask "could I have computed this number at the moment of prediction?" The label window must start after the feature window ends.

- **A** is correct. Those tickets occur after the first day, so they are unknown at prediction time.
- **B** is wrong. It is computed from a past date.
- **C** is wrong. This is known at prediction time.
- **D** is wrong. The window ends before the prediction moment.

## Question 13: C

*What distinguishes ELT from ETL?*

Keeping raw data makes it possible to rebuild derived tables when a transformation turns out to be wrong.

- **A** is wrong. ETL is mostly associated with batch work.
- **B** is wrong. Keeping raw data is one of its main points.
- **C** is correct. Transformation uses the warehouse engine and raw data stays available.
- **D** is wrong. It transforms after loading.

## Question 14: D

*A daily job appends to a table. The scheduler retries it after a timeout and the table now has duplicate rows. Which design prevents this?*

Idempotency is the property. Partition overwrite, merge by key and transactional writes are ways to get it.

- **A** is wrong. This pushes the defect to all consumers and hides legitimate duplicates.
- **B** is wrong. A transient failure then loses a day of data.
- **C** is wrong. Duplicates still appear whenever a batch is retried.
- **D** is correct. Rerunning gives the same final state.

## Question 15: D

*You have 40 GB of Parquet on one machine with 64 GB of memory and need daily aggregations. Which tool is the most proportionate?*

Scale up before scaling out. Measure the largest intermediate result rather than the size on disk.

- **A** is wrong. It is designed for similarity search, not aggregation.
- **B** is wrong. The data is Parquet, and eager loading could exceed memory.
- **C** is wrong. Cluster start-up, shuffles and operations cost more than the job needs.
- **D** is correct. It reads only the needed columns, uses all cores and needs no cluster.

## Question 16: D

*All columns pass schema validation, yet the model degrades. Which check would most likely have caught the problem?*

Combine schema, volume, freshness and distribution checks. Each one detects a different class of failure.

- **A** is wrong. This is style, not quality.
- **B** is wrong. Uniqueness was not the failure described.
- **C** is wrong. This says nothing about the values.
- **D** is correct. Unit changes, new categories and default values pass type checks but shift distributions.

## Question 17: A

*Which set must you use only once, at the end, to estimate generalisation?*

Every decision made by looking at a score leaks information from that set into the model.

- **A** is correct. Repeated use for decisions turns it into a validation set.
- **B** is wrong. It is the source of all splits, not an evaluation set.
- **C** is wrong. It is used repeatedly to choose models and hyperparameters.
- **D** is wrong. It is used to fit parameters.

## Question 18: C

*A medical dataset has 12 images per patient. Random splitting gives 97% accuracy, but a new hospital gets 71%. What is the most likely data issue?*

Split by the unit that will be new in production: patient, customer, device or document. Differences between hospitals may add to the gap, so evaluate across sites too.

- **A** is wrong. Stratification keeps the dataset's own balance and does not create a 26-point gap by itself.
- **B** is wrong. Precision does not create a 26-point gap.
- **C** is correct. The model could recognise patients instead of the condition.
- **D** is wrong. Size does not explain the inflated estimate.

## Question 19: B, D

*Which steps must be fitted on the training split only? (Select all that apply)*

The rule: anything with a fit step belongs inside the training fold. Stateless row-wise transformations are safe anywhere.

- **A** is wrong. It does not learn anything from the data.
- **B** is correct. Both learn from data and leak if they see the test rows.
- **C** is wrong. It is a fixed rule applied to each row independently.
- **D** is correct. These statistics would otherwise contain test information.
