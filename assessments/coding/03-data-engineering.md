# Practical tasks — Module 03: Data Analysis and Data Engineering

Solutions and explanations: `assessments/answer-keys/coding/03-data-engineering.md`

**How to work on a coding challenge:** open its folder, complete `exercise.py`, then run `python -m pytest` in that folder. Running `python exercise.py` prints the demo. Compare it with `expected_output.txt`. Some tasks need extra packages, which are named in the task.

## 1. Customer order features

*Coding challenge · Beginner · pandas core*

Needs: pandas

Folder: `assessments/coding/exercises/03-data-engineering/p01_customer_order/`

**Problem**

Given an `orders` DataFrame with columns `customer_id`, `amount` and `created_at` (datetime), write `customer_features(orders, as_of)` that returns one row per customer, using only orders strictly before `as_of`. Columns: `n_orders`, `total`, `avg_amount` (2 decimals) and `days_since_last`. Sort by `customer_id` and make it the index.

**Input**

A DataFrame and a date string or Timestamp.

**Constraints**

- No Python loops over rows
- Customers without earlier orders do not appear
- Do not modify the input frame

**Starter code**

```python
import pandas as pd


def customer_features(orders: pd.DataFrame, as_of) -> pd.DataFrame:
    raise NotImplementedError
```

**Demo program**

```python
orders = pd.DataFrame({
    "customer_id": ["c1", "c2", "c1", "c2", "c3"],
    "amount": [20.0, 35.5, 14.25, 80.0, 12.0],
    "created_at": pd.to_datetime(["2027-01-03", "2027-01-08", "2027-01-20", "2027-02-11", "2027-01-30"]),
})
print(customer_features(orders, "2027-02-01").to_string())
```

**Expected output of the demo**

```text
             n_orders  total  avg_amount  days_since_last
customer_id                                              
c1                  2  34.25       17.12               12
c2                  1  35.50       35.50               24
c3                  1  12.00       12.00                2
```

**Edge cases**

- An order exactly at the as-of moment is excluded
- Customer with a single order
- No rows before the date

**Validation criteria**

- [ ] All tests pass
- [ ] No `apply` or row loop
- [ ] You can explain what would leak if the filter came after the groupby

## 2. Group-aware dataset split

*Coding challenge · Intermediate · Data quality, versioning and datasets*

Folder: `assessments/coding/exercises/03-data-engineering/p02_group_aware_dataset/`

**Problem**

Write `group_split(groups, test_size, val_size, seed)` where `groups` is a list giving the group id of each row. Return a dictionary with keys `train`, `val` and `test`, each a sorted list of row indexes. No group may appear in two splits. Shuffle the distinct groups deterministically. The number of groups in test and val is `round(fraction × number_of_groups)`.

**Input**

A list of hashable group ids, two fractions and an integer seed.

**Constraints**

- Standard library only
- The same seed gives the same split even if rows arrive in a different order for the same groups
- Raise `ValueError` when no groups would remain for training

**Starter code**

```python
import random


def group_split(groups, test_size=0.2, val_size=0.1, seed=0):
    raise NotImplementedError
```

**Demo program**

```python
patients = ["p1", "p1", "p2", "p3", "p3", "p3", "p4", "p5", "p5", "p6"]
split = group_split(patients, test_size=0.33, val_size=0.17, seed=7)
for name, rows in split.items():
    print(f"{name:5} rows={rows} patients={sorted({patients[i] for i in rows})}")
```

**Expected output of the demo**

```text
train rows=[2, 3, 4, 5, 6] patients=['p2', 'p3', 'p4']
val   rows=[9] patients=['p6']
test  rows=[0, 1, 7, 8] patients=['p1', 'p5']
```

**Edge cases**

- Groups with very different sizes
- Too few groups for the requested fractions
- Same groups in a different row order

**Validation criteria**

- [ ] All tests pass
- [ ] You can explain why `sorted` is needed before `shuffle`
- [ ] You can name the group key for three real problems

## 3. A tiny data quality gate

*Coding challenge · Intermediate · Data quality, versioning and datasets*

Folder: `assessments/coding/exercises/03-data-engineering/p03_a_tiny_data_quality/`

**Problem**

Write `check(rows, rules)` where `rows` is a list of dictionaries and `rules` maps a column name to a dictionary that may contain `required` (bool), `type` (a Python type), `min`, `max`, `allowed` (a set) and `unique` (bool). Return a dictionary `{"valid": [...], "rejected": [(row_index, [reasons])]}`. Reasons are strings such as `"amount: below min"`. The exact suffixes are `missing`, `wrong type`, `below min`, `above max`, `not allowed` and `duplicate`.

**Input**

A list of dictionaries and a rules dictionary.

**Constraints**

- A missing or None value gives only `missing` when required, and no error when optional
- `bool` must not be accepted where `int` or `float` is expected
- After `wrong type`, skip the remaining checks for that column
- Keep the first occurrence of a duplicate and reject later ones

**Starter code**

```python
def check(rows, rules):
    raise NotImplementedError
```

**Demo program**

```python
rules = {
    "id": {"required": True, "type": int, "unique": True},
    "amount": {"required": True, "type": float, "min": 0.0},
    "currency": {"required": True, "allowed": {"EUR", "USD"}},
}
rows = [
    {"id": 1, "amount": 12.5, "currency": "EUR"},
    {"id": 1, "amount": -3.0, "currency": "eur"},
    {"id": 2, "amount": None, "currency": "USD"},
]
result = check(rows, rules)
print(len(result["valid"]), "valid")
for index, reasons in result["rejected"]:
    print(index, reasons)
```

**Expected output of the demo**

```text
1 valid
1 ['id: duplicate', 'amount: below min', 'currency: not allowed']
2 ['amount: missing']
```

**Edge cases**

- Value 0 is valid, not missing
- bool passed as a number
- Several failures in one row

**Validation criteria**

- [ ] All tests pass
- [ ] All reasons for a row are reported together
- [ ] You can decide which rules should block a pipeline and which should warn

## 4. Views, copies and broadcasting

*Output prediction · Intermediate · NumPy foundations*

Needs: numpy

Folder: `assessments/coding/exercises/03-data-engineering/p04_views_copies/`

**Problem**

Predict each printed line, including shapes, then run it.

**Program**

```python
import numpy as np

a = np.arange(6).reshape(2, 3)
row = a[0]
row += 10
print(a.tolist())

mask = a[a > 10]
mask[:] = 0
print(a.sum())

pred = np.array([[1.0], [2.0], [3.0]])
target = np.array([1.0, 2.0, 3.0])
diff = pred - target
print(diff.shape, round(float((diff**2).mean()), 3))
print(float(((pred[:, 0] - target) ** 2).mean()))

print((a - a.mean(axis=0)).tolist())
```

**Validation criteria**

- [ ] You predicted the (3, 3) shape
- [ ] You can add an assertion that would have caught it

## 5. Revenue that does not reconcile

*Debugging exercise · Intermediate · pandas core*

Needs: pandas

Folder: `assessments/coding/exercises/03-data-engineering/p05_revenue_that_does/`

**Problem**

This report should show revenue per country and must match the total of the orders table. It prints too much revenue for DE and loses one order completely. Find both causes and fix them, then add assertions.

**Program**

```python
import pandas as pd


def revenue_by_country(orders, customers):
    merged = orders.merge(customers, on="customer_id", how="inner")
    return merged.groupby("country")["amount"].sum()


if __name__ == "__main__":
    orders = pd.DataFrame({"customer_id": ["1", "1", "2", "3"], "amount": [10.0, 20.0, 5.0, 8.0]})
    customers = pd.DataFrame({"customer_id": ["1", "1", "2"], "country": ["DE", "DE", "FR"], "updated": [1, 2, 1]})
    print(revenue_by_country(orders, customers))
```

**Validation criteria**

- [ ] The total reconciles
- [ ] Both causes named: duplicate keys and inner-join loss
- [ ] Assertions added on row count and total

## 6. Idempotent daily partition job

*Implementation task · Intermediate · Pipelines and ETL*

**Problem**

Write a script `build_day.py --date 2027-01-05` that reads `raw/orders.csv`, keeps orders for that day, validates them and writes `curated/date=2027-01-05/orders.csv` plus `rejected.csv`. Running it twice must give byte-identical output. A crash half way must never leave a partial file visible to readers.

**Expected result**

Two runs produce identical files, a simulated crash before the final rename leaves the previous version intact, and the script logs counts of read, kept and rejected rows.

**Validation criteria**

- [ ] Second run gives identical bytes
- [ ] Crash test documented
- [ ] Reject threshold fails the job
- [ ] Counts are logged

## 7. The 0.98 AUC that collapsed

*Scenario · Advanced · Data quality, versioning and datasets*

**Problem**

A churn model reached AUC 0.98 offline and 0.61 after release. Features include: tenure in days, number of support contacts in the last 30 days (computed on the day the table was extracted), discount offered by the retention team, average monthly spend scaled with statistics from the full table, and plan type from the current customer table. Rows are customer-months, split randomly. List every leakage problem and redesign the dataset.

**Expected result**

At least four separate leakage sources, each with a fix, and a split design that matches how the model is used.

**Validation criteria**

- [ ] At least four sources identified
- [ ] Observation date, feature window and label window defined
- [ ] Time-based split
- [ ] Shared code between training and serving mentioned

## 8. Batch, micro-batch or streaming?

*Design decision · Advanced · Pipelines and ETL*

**Problem**

A marketplace wants three things: fraud checks at checkout (decision within 200 ms), daily demand forecasts, and seller dashboards that are "fresh". Decide the data processing mode for each and justify the cost.

**Expected result**

A decision for each use case based on the required freshness and the cost of being wrong, with a clarifying question for the vague requirement.

**Validation criteria**

- [ ] Different answers for the three cases
- [ ] Asks for a number behind "fresh"
- [ ] Mentions consistency between batch and streaming features
