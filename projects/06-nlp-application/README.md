# Project 06 — Text Classification API: Support Tickets

| | |
|---|---|
| Skill level | Intermediate |
| Skills covered | Text preprocessing, TF-IDF, linear models, label noise, confidence thresholds, FastAPI |
| Prerequisites | Modules 04 and 06 (submodule 1), Project 03 |
| Type | Small project |

## Real-world problem
A web shop receives 3,000 messages a day. They must reach one of six teams: billing, delivery, defect, account, return or product question. Messages contain typing errors and sometimes two topics. Uncertain messages should go to a person instead of the wrong team.

## Requirements
### Functional requirements
1. Analyse `data/train.csv` (1,400 messages): class sizes, length, typical words, duplicates.
2. Train a TF-IDF model with a linear classifier and tune it with cross-validation.
3. Find suspicious labels. About 5% of the training labels are wrong on purpose. Show 15 examples that you would check.
4. Write `predictions.csv` (`id, label`) for `data/test_texts.csv`.
5. Offer `POST /classify` with one to 100 texts. The answer contains label, confidence, the second-best label, `needs_review` and the model version.
6. Choose the review threshold so that the automatically handled messages reach at least 97% precision on your validation data. Report the share of messages that remain automatic.
7. Show the ten most important words for each class.

### Non-functional requirements
- p95 below 30 ms for a single text on a CPU, model file below 20 MB.
- Message texts are not written to the logs.

## Suggested architecture
```mermaid
flowchart LR
  M[message] --> V[validation] --> T[TF-IDF vectoriser] --> K[linear classifier]
  K --> C{confidence above threshold?}
  C -->|yes| A[team queue]
  C -->|no| H[human review]
  H --> L[corrected labels for the next training]
```

## Suggested technology stack
scikit-learn, pandas, FastAPI, pytest, Docker.

## Folder structure
```text
ticket-router/
├── src/router/{train,evaluate,api}.py
├── reports/report.md
├── reports/label-check.csv
├── tests/
└── Dockerfile
```

## Implementation steps
1. Read 60 messages from different classes yourself. Define each class in one sentence.
2. Split by stratified sampling after removing duplicates.
3. Compare word n-grams with character n-grams. Which one is more robust against typing errors?
4. Use out-of-fold predictions to list training examples in which the model strongly disagrees with the label.
5. Choose the threshold on validation data and draw automatic share against precision.
6. Build the API and test batches, empty texts and very long texts.
7. Measure latency with single requests after a warm-up.

## Input examples
```json
{"texts": ["hi team, the parcel with the tablet was left at the wrong door", "invoice?"]}
```

## Expected outputs
```json
{"model_version": "router-3", "results": [
  {"label": "delivery", "confidence": 0.94, "second": "return", "needs_review": false},
  {"label": "billing", "confidence": 0.41, "second": "account", "needs_review": true}]}
```
Confidence values depend on your model. Measured references on the clean test labels: largest class only 0.064 macro F1; TF-IDF with logistic regression 0.953. **Limit to pass: 0.92.**

## Test cases
| Request | Expected |
|---|---|
| Two clear texts | Correct labels in the same order |
| `"texts": []` or 101 texts | 422 |
| Empty text or only spaces | `needs_review: true` or 422, documented |
| Text in another language | `needs_review: true` |
| The same request twice | Identical answer |

## Edge cases
- Messages with two topics (the first one decides in this data set)
- Typing errors in the decisive word
- Numbers and order ids, which must not become important features

## Validation
```text
python validation/check.py predictions.csv
```
The script prints precision, recall and F1 for each class.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Classification quality | 25 | 3 | Limit passed and errors analysed by class |
| Threshold and review process | 25 | 2 | Decision based on a precision target with a chart |
| Label noise analysis | 20 | 2 | Convincing method and examples |
| API and operation | 30 | 2 | Validation, tests, latency, privacy in logs |

## Stretch goals
- Compare with a sentence-embedding model plus a linear classifier
- Retrain with corrected labels and measure the effect
- Ask a language model to label 200 messages and compare cost and quality

## Interview discussion points
- Why did you start with TF-IDF and not with a transformer?
- How did you find wrong labels without reading all 1,400 messages?
- The business wants 100% automation. What do you answer?
- How would you add a seventh team?

## Completion checklist
- [ ] Validation script passes
- [ ] Threshold chosen with a chart and a written reason
- [ ] 15 suspicious labels documented
- [ ] API tests for batches and invalid input
- [ ] Report explains the weakest class with examples
