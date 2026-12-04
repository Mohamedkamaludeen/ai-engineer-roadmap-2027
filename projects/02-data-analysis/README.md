# Project 02 — Exploratory Data Analysis: Late Deliveries

| | |
|---|---|
| Skill level | Beginner to intermediate |
| Skills covered | pandas, data cleaning, descriptive statistics, visualisation, communication |
| Prerequisites | Module 01, Module 02 (descriptive statistics), Module 03 submodules 1 to 4 |
| Type | Small project |

## Real-world problem
A food delivery service in three cities receives complaints about late orders. The operations manager asks: "How bad is it, where does it come from, and what should we look at first?" You receive one CSV export of 90 days that has never been checked.

## Requirements
### Functional requirements
1. Profile `data/deliveries.csv`: rows, types, missing values, duplicates, impossible values.
2. Clean the data in documented steps and count the rows that each step affects.
3. Answer the questions in `expected/findings.json` with the same keys. An order is *late* if it takes more than 45 minutes. Peak hours are 12, 13, 18, 19 and 20 (hour of the order time).
4. Create four to six charts that support your findings.
5. Write a one-page summary for the manager with three findings, one recommendation and the limits of the analysis.
6. Save your results as `findings.json`.

### Non-functional requirements
- The notebook runs from top to bottom in a fresh kernel and gives the same numbers.
- Cleaning code lives in a tested module and not only in notebook cells.
- Every chart has units and a title that states the finding.

## Suggested architecture
```mermaid
flowchart LR
  R[raw CSV, never changed] --> C[clean.py: steps with counts]
  C --> D[clean table]
  D --> N[notebook: questions and charts]
  N --> F[findings.json]
  N --> S[one-page summary]
```

## Suggested technology stack
Python, pandas, Matplotlib, Jupyter, pytest.

## Folder structure
```text
delivery-analysis/
├── data/raw/deliveries.csv
├── src/clean.py
├── notebooks/analysis.ipynb
├── reports/summary.md
├── reports/figures/
├── findings.json
└── tests/test_clean.py
```

## Implementation steps
1. Load the file with explicit types. `order_id` and `courier_id` are text.
2. Write down ten questions about the data before you look at charts.
3. Find the five planted problems: exact duplicates, distances stored in metres, durations of −1, different spellings of cities, and missing values.
4. Decide on a rule for each problem. Use: remove exact duplicates; divide distances above 100 by 1000; remove orders with a duration of 0 or less; repair spaces and capital letters in cities; keep rows with missing distance or rating.
5. Write `clean()` with a log of counts and test each rule with three to five rows.
6. Calculate the findings, then plot the distribution of minutes, late share by hour, and minutes by distance and weather.
7. Examine the missing ratings: are they missing at random?
8. Write the summary, starting with the conclusion.

## Input examples
```text
order_id,ordered_at,city,courier_id,distance_km,weather,minutes,rating
D00017,2027-02-11 19:24,Kandy,044,2.9,rain,47,
D01203,2027-01-30 12:08,COLOMBO,101,3400.0,clear,29,5.0
```

## Expected outputs
`expected/findings.json` contains all numbers, for example:

| Finding | Value |
|---|---|
| Rows before and after cleaning | 3037 → 2991 |
| Median and 95th percentile of minutes | 30 and 53 |
| Share of late orders | 11.2% |
| Median with rain and without rain | 36 and 28 minutes |
| Late share in peak hours and otherwise | 13.4% and 7.1% |
| Orders without a rating: all and late ones | 22.8% and 56.8% |

Charts and text are not compared word by word. Use the rubric.

## Test cases
| Input | Expected |
|---|---|
| Distances 3.2, 3200, missing | 3.2, 3.2, missing |
| Two identical rows | One row, counter 1 |
| Cities `"kandy "`, `"KANDY"` | Both `Kandy` |
| Minutes −1, 0, 12 | Only the order with 12 remains |

## Edge cases
- A distance of exactly 100 km, which is kept by the rule
- Orders with the same id and different content are not exact duplicates
- Median and mean differ because of slow orders

## Validation
```text
python validation/check.py findings.json
```
Counts must match exactly. Other numbers may differ by 2%. If a value differs, check the order of your cleaning steps first. The reference code is `assessments/answer-keys/projects/02_delivery_analysis.py`.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Correct findings | 30 | 3 | Validation passes |
| Cleaning decisions | 25 | 2 | Each rule has a reason, a count and a test |
| Visualisation | 20 | 2 | Honest, readable charts with clear titles |
| Communication | 25 | 2 | A manager understands the summary in two minutes |

## Stretch goals
- Estimate how many late orders would be avoided if rain had no effect, and explain the assumption
- Rebuild the analysis in SQL with DuckDB
- Compare couriers fairly by taking distance and weather into account

## Interview discussion points
- Ratings are missing more often for late orders. What does this mean for the average rating?
- How did you notice that some distances were in metres?
- Which of your statements are about correlation and not about causes?
- What would you ask the team that exports the data?

## Completion checklist
- [ ] `validation/check.py` passes
- [ ] Notebook runs in a fresh kernel without errors
- [ ] Cleaning module has tests for each rule
- [ ] Four to six charts with units and conclusions in the title
- [ ] One-page summary reviewed by a person who does not know the data
