# Solutions — Module 03: Data Analysis and Data Engineering

## 1. Customer order features

*Coding challenge*

**Reference solution**

```python
import pandas as pd


def customer_features(orders: pd.DataFrame, as_of) -> pd.DataFrame:
    as_of = pd.Timestamp(as_of)
    past = orders.loc[orders["created_at"] < as_of]
    features = past.groupby("customer_id").agg(
        n_orders=("amount", "size"),
        total=("amount", "sum"),
        avg_amount=("amount", "mean"),
        last=("created_at", "max"),
    )
    return (
        features.assign(
            avg_amount=lambda d: d["avg_amount"].round(2),
            days_since_last=lambda d: (as_of - d["last"]).dt.days,
        )
        .drop(columns="last")
        .sort_index()
    )
```

**Explanation**

Filtering by `as_of` before aggregating is what makes the features point-in-time correct. Named aggregation gives readable columns in one pass. The strict comparison matters: an order at the prediction moment belongs to the future.

## 2. Group-aware dataset split

*Coding challenge*

**Reference solution**

```python
import random


def group_split(groups, test_size=0.2, val_size=0.1, seed=0):
    names = sorted(set(groups), key=str)
    n_test = round(test_size * len(names))
    n_val = round(val_size * len(names))
    if n_test + n_val >= len(names):
        raise ValueError("no groups left for training")
    random.Random(seed).shuffle(names)
    owner = {}
    for position, name in enumerate(names):
        owner[name] = "test" if position < n_test else "val" if position < n_test + n_val else "train"
    split = {"train": [], "val": [], "test": []}
    for index, name in enumerate(groups):
        split[owner[name]].append(index)
    return split
```

**Explanation**

Sorting the distinct ids before shuffling removes the dependence on set ordering and row order, so the split is reproducible. Splitting whole groups prevents the model from being tested on a customer it has already seen. Row counts will not match the fractions exactly, which is the correct trade.

## 3. A tiny data quality gate

*Coding challenge*

**Reference solution**

```python
def check(rows, rules):
    valid, rejected = [], []
    seen = {column: set() for column, rule in rules.items() if rule.get("unique")}
    for index, row in enumerate(rows):
        reasons = []
        for column, rule in rules.items():
            value = row.get(column)
            if value is None:
                if rule.get("required"):
                    reasons.append(f"{column}: missing")
                continue
            expected = rule.get("type")
            if expected and (
                not isinstance(value, expected) or (isinstance(value, bool) and expected is not bool)
            ):
                reasons.append(f"{column}: wrong type")
                continue
            if "min" in rule and value < rule["min"]:
                reasons.append(f"{column}: below min")
            if "max" in rule and value > rule["max"]:
                reasons.append(f"{column}: above max")
            if "allowed" in rule and value not in rule["allowed"]:
                reasons.append(f"{column}: not allowed")
            if column in seen:
                if value in seen[column]:
                    reasons.append(f"{column}: duplicate")
                seen[column].add(value)
        if reasons:
            rejected.append((index, reasons))
        else:
            valid.append(row)
    return {"valid": valid, "rejected": rejected}
```

**Explanation**

Collecting all reasons per row makes the reject report useful to the producer of the data. Testing `is None` instead of truthiness keeps legitimate zeros. Real tools add distribution checks and reports, but the core loop is the same.

## 4. Views, copies and broadcasting

*Output prediction*

**Output**

```text
[[10, 11, 12], [3, 4, 5]]
45
(3, 3) 1.333
0.0
[[3.5, 3.5, 3.5], [-3.5, -3.5, -3.5]]
```

**Explanation**

`a[0]` is a view, so `+=` changes `a`. Boolean indexing makes a copy, so zeroing `mask` does nothing to `a`. Subtracting shapes (3, 1) and (3,) broadcasts to (3, 3), which turns a perfect prediction into a loss of 1.333. Selecting the column first gives the correct 0.0. The last line centres each column with a broadcast of shape (3,).

## 5. Revenue that does not reconcile

*Debugging exercise*

**Reference solution**

```python
import pandas as pd


def revenue_by_country(orders, customers):
    latest = customers.sort_values("updated").drop_duplicates("customer_id", keep="last")
    merged = orders.merge(latest, on="customer_id", how="left", validate="many_to_one")
    assert len(merged) == len(orders), "join changed the number of orders"
    result = merged.assign(country=merged["country"].fillna("UNKNOWN")).groupby("country")["amount"].sum()
    assert abs(result.sum() - orders["amount"].sum()) < 1e-9, "revenue does not reconcile"
    return result


if __name__ == "__main__":
    orders = pd.DataFrame({"customer_id": ["1", "1", "2", "3"], "amount": [10.0, 20.0, 5.0, 8.0]})
    customers = pd.DataFrame({"customer_id": ["1", "1", "2"], "country": ["DE", "DE", "FR"], "updated": [1, 2, 1]})
    for country, amount in revenue_by_country(orders, customers).items():
        print(country, amount)
```

**Output of the corrected program**

```text
DE 30.0
FR 5.0
UNKNOWN 8.0
```

**Explanation**

Customer 1 has two rows in the customer table (a history of updates), so each of that customer's orders was counted twice. Customer 3 is missing from the customer table, so the inner join dropped the order. Keep one row per key, use a left join, and label unknowns instead of losing them. `validate="many_to_one"` turns a silent error into an exception.

## 6. Idempotent daily partition job

*Implementation task*

**Model answer**

Parse the date argument and fail on invalid input. Stream the raw file with `csv.DictReader`, filter by event date, and validate each row into valid or rejected lists. Sort by order id so the output is deterministic. Write both files into a temporary directory beside the target, flush them, then replace the target. On one filesystem `os.replace` is atomic for a single file, so either write one file per partition or write to a versioned directory and atomically update a small pointer file that readers follow. Log the counts and exit with a non-zero code if the reject rate passes a threshold. Never append.

**Explanation**

Determinism plus atomic replacement gives idempotency. The same pattern appears in object storage as "write new files, then commit a manifest", which is what table formats do for you.

## 7. The 0.98 AUC that collapsed

*Scenario*

**Model answer**

1. Support contacts are computed at extraction time, so old rows contain contacts made long after the prediction month; compute the window relative to each row's observation date. 2. The retention discount is offered because a customer is about to leave, so it encodes the outcome; remove it unless it was granted before the observation date for other reasons. 3. Scaling uses statistics from the whole table including test; fit it inside the training fold. 4. Plan type comes from the current table, so churned customers may show "cancelled" or a downgraded plan; use the plan valid at the observation date. 5. A random split over customer-months puts the same customer, and future months, into training; split by time, train on earlier months and test on later ones, and consider keeping customers disjoint to measure generalisation to new customers. Redesign: define the observation date, a feature window that ends before it, a gap that reflects data delay, and a label window after it. Then rebuild with one function shared between training and serving.

**Explanation**

Near-perfect offline results on a human behaviour problem should trigger suspicion, not celebration. Each feature failed the same test: could it have been known at that moment?

## 8. Batch, micro-batch or streaming?

*Design decision*

**Model answer**

Fraud: the decision needs features such as the number of cards used by this device in the last 10 minutes, so maintain streaming aggregates in a low-latency store and combine them with batch features computed nightly; deduplicate events and define behaviour when the stream lags. Forecasts: daily batch is enough because decisions are made daily; a streaming system would add cost with no benefit. Dashboards: ask what "fresh" means. If 15 minutes is acceptable, micro-batch incremental loads are cheaper and easier to backfill than streaming. Keep the raw event log as the common source so that streaming and batch definitions can be reconciled, and test that both calculate the same feature value.

**Explanation**

Freshness is a requirement with a price. Streaming brings state management, late data and harder testing, so it should be reserved for decisions that lose value within seconds or minutes.
