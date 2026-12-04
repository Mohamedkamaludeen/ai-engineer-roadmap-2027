# Project 03 — Machine Learning Prediction API: Monthly Rent

| | |
|---|---|
| Skill level | Intermediate |
| Skills covered | scikit-learn pipelines, baselines, time-based validation, FastAPI, Pydantic, Docker |
| Prerequisites | Modules 01 to 04 |
| Type | Small project |

## Real-world problem
A property website wants to show owners a fair monthly rent while they enter their flat. Prices rise over time, some fields are missing, and the answer must arrive while the user is still typing.

## Requirements
### Functional requirements
1. Explore `data/train.csv` (4,200 listings, sorted by date) and document three observations.
2. Create two baselines: the median rent per city, and the median rent per square metre and city multiplied by the area.
3. Train at least two model families in a scikit-learn pipeline with validation on the latest part of the training period.
4. Write `predictions.csv` (`id, monthly_rent`) for `data/test_features.csv`.
5. Offer `GET /health` with `model_version`, and `POST /predict` with the fields `listed_on, city, area_m2, rooms, floor, year_built (may be null), distance_center_km, has_balcony`. The answer contains `monthly_rent` and `model_version`.
6. Reject invalid input with status 422. Unknown cities must never cause a 500.
7. Write a model card: purpose, data, metric by city, limits.

### Non-functional requirements
- p95 below 100 ms on a laptop for a single request.
- Training and serving use the same feature function.
- The container starts with one command, and the model file is loaded once.

## Suggested architecture
```mermaid
flowchart LR
  subgraph Training
    T[train.csv] --> F[features] --> M[pipeline] --> J[model file with version]
  end
  subgraph Serving
    C[client] --> V[Pydantic validation] --> F2[same features] --> P[prediction]
  end
  J --> P
```

## Suggested technology stack
Python, pandas, scikit-learn, joblib, FastAPI, uvicorn, pytest, Docker.

## Folder structure
```text
rent-api/
├── src/rent/
│   ├── features.py
│   ├── train.py
│   └── api.py
├── models/               # not in Git, created by train.py
├── reports/model-card.md
├── tests/
├── Dockerfile
└── pyproject.toml
```

## Implementation steps
1. Plot rent against area, city and time. Note the trend over time.
2. Hold back the latest 15% of the training data for validation. Do not shuffle.
3. Measure both baselines, then ridge regression, then gradient boosting.
4. Analyse the errors by city, size and age of the building.
5. Train the chosen model on all training data and save it with version, validation error and date.
6. Write the predictions for the test listings and run the first check.
7. Build the API with a lifespan handler that loads the model. Add tests with `TestClient`.
8. Build the container and run the contract check against it.

## Input examples
```json
{"listed_on": "2026-08-01", "city": "Northport", "area_m2": 70, "rooms": 3, "floor": 2,
 "year_built": 1998, "distance_center_km": 3.2, "has_balcony": true}
```

## Expected outputs
```json
{"monthly_rent": 1043.18, "model_version": "rent-20270214"}
```
The number depends on your model. These results were measured on `validation/test_labels.csv` (mean absolute error, lower is better):

| System | MAE |
|---|---|
| Median per city | 284.5 |
| Rent per m² and city × area | 122.2 |
| Ridge regression | 87.7 |
| Histogram gradient boosting | 81.3 |
| **Limit to pass** | **102** |

## Test cases
| Request | Expected |
|---|---|
| Valid flat | 200, plausible rent between 400 and 2500 |
| Same flat with 110 m² | Higher rent |
| `year_built: null` | 200 |
| `area_m2: -5`, `rooms: "many"`, missing field | 422 |
| City `Atlantis` | 200 or 422, never 500 |
| 60 parallel requests | All succeed and are not mixed up |

## Edge cases
- Listings later than all training data (the trend continues)
- Very small and very large flats outside the training range
- Missing construction year

## Validation
```text
python validation/check_predictions.py predictions.csv
python validation/check_api.py http://127.0.0.1:8000
```
The test labels are in the folder so that you can check yourself. Look at them only through the script. Reference: `assessments/answer-keys/projects/03_rent_api.py`.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Model quality and method | 30 | 3 | Passes the limit, baselines and time-based validation shown |
| API correctness | 30 | 3 | All contract checks pass |
| Engineering | 25 | 2 | Shared features, tests, container, versioned model |
| Documentation | 15 | 2 | Model card with errors by segment and limits |

## Stretch goals
- Return an interval (for example the 10% and 90% quantiles) and check its coverage
- Explain each prediction with the three most important factors
- Log inputs and compare their distribution with the training data

## Interview discussion points
- Why is a random split too optimistic here?
- Your model is only 6 points better than ridge regression. Which one do you deploy?
- What happens if the web team sends the area in square feet?
- How would you notice that the model has become outdated?

## Completion checklist
- [ ] Both baselines measured before any model
- [ ] Prediction check passes
- [ ] API check passes against the running container
- [ ] Unit and API tests run in CI
- [ ] Model card contains errors by city and known limits
