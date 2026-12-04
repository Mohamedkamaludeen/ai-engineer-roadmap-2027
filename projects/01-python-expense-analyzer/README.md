# Project 01 — Python CLI Expense Analyzer

| | |
|---|---|
| Skill level | Beginner |
| Skills covered | Python basics, collections, dataclasses, file handling, Decimal, argparse, pytest |
| Prerequisites | Module 01, submodules 1 to 10 |
| Type | Small project |

## Real-world problem
A small company exports its expenses from a bank tool as CSV. The export contains broken rows, different number formats and duplicates. The owner wants a reliable monthly report and a list of rows that need attention, without opening a spreadsheet.

## Requirements
### Functional requirements
1. Command: `python -m expense_analyzer <csv_file> --out <folder>`
2. Read a CSV file with the columns `id, date, description, category, amount`. Descriptions may contain commas inside quotes.
3. Check each row in this order and reject it with the first reason that applies: `missing id`, `duplicate id` (an earlier *valid* row has the same id), `invalid date` (not `YYYY-MM-DD` or not a real day), `missing amount`, `invalid amount`, `amount must be positive`.
4. Clean values: remove surrounding spaces, write categories in lower case, use `uncategorised` for an empty category, accept thousands separators such as `1,299.99`.
5. Calculate total, monthly spending, category breakdown with share, highest category and average transaction.
6. Write `summary.json`, `report.txt` and `invalid_records.csv` (line number in the source file, id, reason), and print the report.
7. Sort categories by total from high to low, then by name.
8. If the file is missing or has missing columns, print one clear line to stderr and end with exit code 2.

### Non-functional requirements
- Use `Decimal` for money and round half up to two decimals only when you write a result, never per row.
- Standard library only for the program itself. Type hints everywhere; a type checker reports no errors.
- The output must be identical on each run and on each operating system (`\n` line endings, UTF-8).

## Suggested architecture
```mermaid
flowchart LR
  CSV[CSV file] --> P[parse and validate rows]
  P -->|valid| A[aggregate with Decimal]
  P -->|invalid| I[invalid_records.csv]
  A --> S[summary.json]
  S --> R[report.txt and terminal]
```
Keep parsing, calculation and output in separate functions. The calculation must not know about files.

## Suggested technology stack
Python 3.12 or newer, `csv`, `decimal`, `dataclasses`, `argparse`, `json`, pytest, a linter and a type checker.

## Folder structure
```text
expense-analyzer/
├── pyproject.toml
├── src/expense_analyzer/
│   ├── __init__.py
│   ├── __main__.py      # calls main()
│   ├── parsing.py       # rows to Expense objects or reasons
│   ├── reporting.py     # totals and text report
│   └── cli.py           # arguments, files, exit codes
└── tests/
```

## Implementation steps
1. Create the project with `pyproject.toml` and an empty test that runs.
2. Write `Expense` as a frozen dataclass and `parse_amount` with tests for `12`, `1,299.99`, `twelve`, `NaN` and an empty text.
3. Write the row validation with one test for each reason and one for their order.
4. Load the file with `csv.DictReader` and collect the physical line number of invalid rows.
5. Calculate the summary. Test it with three rows that you can calculate by hand.
6. Create the report text and compare it with `expected/small/report.txt` character by character.
7. Add the command line with exit codes, and test it through `main([...])`.
8. Run the validation script on all three data sets.

## Input examples
`data/expenses.csv` (89 rows), `data/expenses_small.csv` (4 rows) and `data/expenses_empty.csv` (header only).
```text
id,date,description,category,amount
S1,2027-04-01,"Tea, two cups",dining,10.005
S2,2027-04-30,Tram,Transport,10.005
S3,2027-05-01,Laptop,software,"1,299.99"
S3,2027-05-02,Laptop again,software,"1,299.99"
```

## Expected outputs
The folders `expected/main`, `expected/small` and `expected/empty` contain the exact files. The main report begins like this:
```text
EXPENSE REPORT
Valid records:       80
Invalid records:     9
Total:               4015.80
Average transaction: 50.20
Highest category:    groceries
```
| Result | Main data set |
|---|---|
| Monthly spending | 2027-01: 1742.33, 2027-02: 1421.20, 2027-03: 852.27 |
| Highest spending category | groceries with 1044.97 (26.0%) |
| Average transaction value | 50.20 |
| Invalid records | 9, each with line and reason |

## Test cases
| Input | Expected |
|---|---|
| Three valid rows in two months | Two months in ascending order, correct total |
| Amount `1,299.99` | 1299.99 |
| Two rows with the same id, the first one invalid | The second row is valid |
| Amounts 10.005 and 10.005 in different categories | Each category shows 10.01, the total shows 20.01 |
| Category `"  Dining "` | Counted as `dining` |
| File does not exist | Exit code 2, message on stderr, no traceback |

## Edge cases
- File with only a header: all totals are `0.00` and the highest category is `-`
- 30 February, date in another format, amount `NaN` or `0`
- Commas and quotes inside descriptions
- All rows invalid

## Validation
```text
python validation/check.py "python -m expense_analyzer"
```
The script runs your command on all data sets, compares the three files line by line and shows the first difference. If you are stuck after an honest attempt, compare your code with `assessments/answer-keys/projects/01_expense_analyzer.py`.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Correct results | 40 | 4 | All validation checks pass |
| Code quality | 25 | 2 | Small typed functions, calculation separated from files |
| Tests | 20 | 2 | Each rejection reason and rounding is tested |
| Usability | 15 | 2 | Helpful errors, help text, README |

## Stretch goals
- Budgets per category from a TOML file, with a warning when one is exceeded
- Process a file of 5 GB with constant memory
- An HTML report with a bar chart made of plain HTML

## Interview discussion points
- Why is `Decimal` necessary here, and where exactly do you round?
- How would you make the program work for a file that does not fit into memory?
- Why does the order of the validation rules matter?
- How did you test the command line without starting a new process?

## Completion checklist
- [ ] All checks of `validation/check.py` pass
- [ ] At least 15 unit tests, including each rejection reason
- [ ] Type checker and linter report no errors
- [ ] Another person can install and run the tool with your README
- [ ] I can explain where rounding takes place and why
