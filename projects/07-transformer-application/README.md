# Project 07 — Transformer-Based Text Application: FAQ Matcher

| | |
|---|---|
| Skill level | Intermediate |
| Skills covered | Hugging Face models, sentence embeddings, pooling, thresholds, comparison with a baseline, latency |
| Prerequisites | Module 06, Project 06 |
| Type | Small project |

## Real-world problem
Customers describe their problem in their own words: "I sent everything back last week and still have no money." The help page says: "When do I get my refund?" Word search fails because the sentences share hardly any words. Build a service that finds the right FAQ entry and knows when there is none.

## Requirements
### Functional requirements
1. Measure a TF-IDF baseline on `data/faqs.jsonl` (20 entries) and `data/queries.jsonl` (48 queries, 8 of them without a matching entry).
2. Embed FAQs and queries with at least two pretrained sentence-embedding models. Load tokeniser and model yourself at least once and implement the pooling that the model card describes.
3. Compare: FAQ question only, answer only, question and answer together.
4. Choose a rule for "no matching entry" and explain how you set the threshold with so little data.
5. Add a cross-encoder that reorders the best candidates, and measure its benefit and cost.
6. Write `matches.jsonl` with ranking and `answered` for each query.
7. Offer a small web page or API that shows the best entry, or a contact option.

### Non-functional requirements
- p95 below 150 ms per query on a CPU without the cross-encoder.
- Model names and revisions are pinned in the configuration.

## Suggested architecture
```mermaid
flowchart LR
  F[FAQ entries] --> E1[encoder, once] --> X[(embeddings with model id)]
  Q[query] --> E2[same encoder] --> S[cosine similarity] --> K[top 5]
  X --> S
  K --> R[cross-encoder] --> T{score above threshold?}
  T -->|yes| A[answer]
  T -->|no| C[contact option]
```

## Suggested technology stack
Transformers or sentence-transformers, PyTorch, NumPy, FastAPI, pytest.

## Folder structure
```text
faq-matcher/
├── src/faq/{encode,search,evaluate,api}.py
├── config.toml            # model id, revision, threshold
├── reports/comparison.md
└── tests/
```

## Implementation steps
1. Run the baseline and look at ten failures. Which words would have been needed?
2. Encode three sentences by hand: tokenise, run the model, pool with the attention mask, normalise. Compare with the library's result.
3. Build the evaluation function for hit@1, hit@3 and both abstention rates before you try models.
4. Compare the models and the three text variants in one table.
5. Use leave-one-out or cross-validation over the queries to choose the threshold.
6. Add the cross-encoder and measure latency with and without it.
7. Build the API and store model id, revision and dimension with the embeddings. Refuse to start if they do not match.

## Input examples
```json
{"id": "U07", "text": "The strap of my rucksack tore after a year"}
```

## Expected outputs
```json
{"id": "U07", "ranking": ["F09", "F03", "F10"], "answered": true}
```
Measured baseline (TF-IDF over question and answer): hit@1 10.0%, hit@3 20.0%. **Limits to pass:** hit@1 at least 65%, hit@3 at least 85%, at least 50% of the queries without an entry correctly refused, at most 20% wrongly refused. These limits are targets set by the author, and were not measured with a specific model.

## Test cases
| Test | Expected |
|---|---|
| A FAQ question as query | Its own entry at rank 1 |
| Batch of one and of 16 | Same vector for the same text (difference below 1e-4) |
| Padding with a longer sentence in the batch | The vector of the short sentence does not change |
| Embeddings from another model id | Clear error at start |

## Edge cases
- Very short queries such as "refund?"
- Two suitable entries, for example "return" and "refund"
- Queries in another language
- Texts longer than the model's limit

## Validation
```text
python validation/check.py matches.jsonl
```

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Retrieval quality | 30 | 2 | All limits passed, errors discussed |
| Understanding of the model | 25 | 2 | Own pooling equals the library, mask handled correctly |
| Fair comparison | 25 | 2 | Same evaluation for baseline, models and variants, with latency |
| Abstention | 20 | 2 | Threshold justified despite little data |

## Stretch goals
- Fine-tune the encoder with invented paraphrases and test on the original queries
- Support German and English queries with a multilingual model
- Add new FAQ entries while the service is running

## Interview discussion points
- Why does mean pooling need the attention mask?
- Why is a threshold from 48 queries uncertain, and what would you do in production?
- When is the cross-encoder worth its latency?
- How would the system change with 2 million entries?

## Completion checklist
- [ ] Baseline, two models and three text variants in one table
- [ ] Own encoding function agrees with the library
- [ ] Validation script passes
- [ ] Model revision pinned and checked at start
- [ ] Ten failures analysed
