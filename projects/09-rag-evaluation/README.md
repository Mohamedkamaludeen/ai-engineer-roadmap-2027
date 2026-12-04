# Project 09 — RAG Evaluation System

| | |
|---|---|
| Skill level | Advanced |
| Skills covered | Metrics, datasets, judge calibration, regression gates, reporting, CI |
| Prerequisites | Module 13, Project 08 |
| Type | Flagship project |

## Real-world problem
The team improves its handbook assistant every week and discusses whether it became better. Demos convince nobody any more. You build the system that answers the question with numbers, finds the weak stage and blocks releases that damage important answers.

## Requirements
### Functional requirements
1. Read recorded results from `data/recorded_answers.jsonl` (37 questions), `human_labels.jsonl` and `judge_labels.jsonl`.
2. Calculate the metrics below with exactly these definitions and write `metrics.json`.
3. Measure the recorded LLM judge against the human labels and explain why its pass rate is misleading.
4. Run your own Project 08 application on its questions with parallel requests, retries and a cache, and evaluate the result with the same code.
5. Compare two versions: overall, by question type, list of improved and worsened questions, confidence interval by paired bootstrap.
6. Provide a gate with rules in a file and a non-zero exit code.
7. Create a report as a single HTML or Markdown file that shows the failures first.

| Metric | Definition |
|---|---|
| `recall@k` | Mean over answerable questions: relevant documents in the first k ÷ number of relevant documents |
| `mrr@k` | Mean of 1 ÷ rank of the first relevant document in the first k, otherwise 0 |
| `ndcg@k` | Binary relevance, discount log₂(rank + 1), ideal value from min(k, number of relevant documents) |
| `faithfulness` | Mean over questions that were answered: supported claims ÷ all claims |
| `citation_precision` | Supporting citations ÷ all citations of answered questions |
| `correctness` | Share of all questions that people judged as correct |
| `false_abstention_rate` | Abstentions among answerable questions |
| `missed_abstention_rate` | Answers among unanswerable questions |
| `correctness_by_type` | Correctness for each value of `type` |
| `failures_by_stage` | Number of human `failure_stage` values |
| `judge` | `agreement`, `accepts_good_answers` (true positive rate), `detects_bad_answers` (true negative rate), `pass_rate_reported` |

Values for k are 1, 3 and 5. Round to three decimals.

### Non-functional requirements
- All metric functions have tests with examples that were calculated by hand.
- The same input gives the same numbers. The bootstrap uses a seed.
- A run is stored with the versions of data, prompt, model and code.

## Suggested architecture
```mermaid
flowchart LR
  DS[(versioned dataset)] --> RUN[runner with cache] --> OUT[(recorded answers)]
  APP[application under test] --> RUN
  OUT --> M[metrics in code]
  OUT --> J[judge, calibrated] 
  H[human labels] --> J
  M --> REP[report: failures first]
  J --> REP
  REP --> G{gate rules} -->|pass| OK[release]
  G -->|fail| STOP[blocked with reasons]
```

## Suggested technology stack
Python, Pydantic, pytest, asyncio, GitHub Actions. Optional: Ragas or DeepEval to compare their definitions with yours.

## Folder structure
```text
rag-eval/
├── src/rageval/{schema,metrics,judge,runner,compare,gate,report}.py
├── datasets/handbook/v1/
├── rules.toml
├── runs/
├── tests/
└── .github/workflows/evaluation.yml
```

## Implementation steps
1. Define the record schema and validate all input files.
2. Write each metric with two hand-calculated tests before you look at the expected file.
3. Produce `metrics.json` and compare it with the expected values.
4. Write half a page about the judge: agreement 0.73, but only 25% of the bad answers detected. What would you change?
5. Connect your application from Project 08 through a small adapter.
6. Add the paired bootstrap, and compare two versions of your prompt.
7. Write the gate rules: no critical question may fail, overall at most 2 points worse, each type with at least 5 questions at most 10 points worse.
8. Let the CI run a small set for each change and the full set once a day.

## Input examples
```json
{"id": "Q05", "type": "table", "answerable": true, "relevant_docs": ["shipping-guide"],
 "retrieved": ["shipping-guide", "store-hours"], "answer": "Express delivery to Switzerland costs 24.90 EUR.", "abstained": false,
 "claims": [{"text": "Express delivery to Switzerland costs 24.90 EUR.", "supported": false}],
 "citations": [{"doc": "shipping-guide", "supports_claim": false}]}
```

## Expected outputs
`expected/metrics.json` contains all values. The most important ones:

| Metric | Value |
|---|---|
| recall@1, @3, @5 | 0.833, 0.879, 0.939 |
| faithfulness | 0.806 |
| citation precision | 0.774 |
| correctness | 0.676 |
| missed abstention rate | 0.5 |
| failures by stage | content 1, generation 9, retrieval 2 |
| judge | agreement 0.73, detects bad answers 0.25, reported pass rate 0.892 |

## Test cases
| Test | Expected |
|---|---|
| Relevant {a, b}, results [c, a, d, b], k = 2 | recall 0.5, mrr 0.5 |
| Perfect ranking | All retrieval metrics 1.0 |
| Only unanswerable questions | No division by zero |
| Baseline compared with itself | No worse and no better questions, gate passes |
| One critical question fails | Gate returns a non-zero exit code and names the question |

## Edge cases
- Abstained answers have no claims and do not count for faithfulness
- Duplicate documents in the results
- Question types with one or two questions
- Questions that exist in only one of the two versions

## Validation
```text
python validation/check.py my_metrics.json
```
Reference for the definitions: `assessments/answer-keys/projects/09_rag_metrics.py`.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Correct metrics | 30 | 4 | Validation passes, hand-calculated tests |
| Judge calibration | 20 | 2 | Error rates explained and consequences drawn |
| Comparison and gate | 25 | 2 | Paired interval, slices, clear reasons |
| Usability of the report | 15 | 2 | The next action is visible in one minute |
| Automation | 10 | 2 | Runs in CI with stored versions |

## Stretch goals
- Write your own judge for "supports the claim" and reach at least 80% detection of bad citations
- Add an evaluation for costs and latency to the gate
- Sample real questions from the running application and add a review page

## Interview discussion points
- The judge reports 89% and people say 68%. Which number do you show, and what do you change?
- Why are nine of twelve failures in the generation stage although recall@5 is high?
- How large would the dataset have to be to detect an improvement of 3 points?
- How do you prevent the team from optimising only for the metric?

## Completion checklist
- [ ] `validation/check.py` passes
- [ ] Each metric has tests with values calculated by hand
- [ ] Judge error rates documented with a conclusion
- [ ] Two versions of the own application compared with an interval
- [ ] Gate blocks a deliberately bad change in CI
