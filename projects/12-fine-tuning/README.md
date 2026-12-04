# Project 12 — Fine-Tuned Model Experiment

| | |
|---|---|
| Skill level | Advanced |
| Skills covered | Dataset preparation, chat templates, LoRA or QLoRA, controlled evaluation, cost analysis |
| Prerequisites | Module 12, Project 06 |
| Type | Small project |

## Real-world problem
Customer messages must be converted into JSON with five fields for an internal system. A large hosted model does it well but is slow and expensive at the planned volume. Can a small open model with an adapter do the job, and is it worth the effort?

## Requirements
### Functional requirements
1. Write the hypothesis and the success criteria before you train.
2. Use `data/train.jsonl` (440 examples), `data/validation.jsonl` (60) and `data/test_inputs.jsonl` (120 without answers).
3. Check the data: duplicates between the parts, class balance, valid JSON, length in tokens.
4. Measure at least three systems on the test inputs: small model with a short prompt, small model with your best few-shot prompt, and small model with a LoRA or QLoRA adapter. Add a larger model if you can.
5. Show one tokenised training example with its labels, and prove that only the answer is learned.
6. Run a smoke test with 20 examples before the real training.
7. Save `outputs.jsonl` per system with id, raw output and latency.
8. Test ten general questions and ten refusal cases before and after training.
9. Write a report with a decision.

### Non-functional requirements
- Everything runs on one GPU with 16 GB or on a free notebook service with a model of 0.5 to 3 billion parameters.
- Seeds, versions, data hash and configuration are stored with the adapter.

## Suggested architecture
```mermaid
flowchart LR
  D[train + validation] --> T[chat template + label mask] --> Q[4-bit or 16-bit base model] --> L[LoRA training] --> A[adapter + metadata]
  A --> M[merged model]
  P1[short prompt] --> E[same test inputs]
  P2[few-shot prompt] --> E
  M --> E
  E --> R[valid JSON, field accuracy, interval, latency, cost]
```

## Suggested technology stack
Transformers, PEFT, TRL, bitsandbytes, PyTorch. A managed fine-tuning service is a possible alternative.

## Folder structure
```text
ticket-json-adapter/
├── src/{data_check,train,generate,compare}.py
├── configs/lora.yaml
├── adapters/<name>/{adapter files, card.md}
├── outputs/
└── reports/report.md
```

## Implementation steps
1. Define success, for example: at least 98% valid JSON, at least 90% completely correct answers, less than half of the latency of the large model.
2. Generate baseline outputs with the short and the few-shot prompt, and score them.
3. Analyse the errors. Are they about format or understanding?
4. Print the masked training example and run the smoke test.
5. Train with a standard configuration (rank 8 to 16, learning rate around 2e-4, one to three epochs).
6. Generate the outputs with the merged model, score them, and compare them with the unmerged one.
7. Change one thing at most twice, for example the number of examples (110, 220, 440).
8. Write the report with the decision and the cost of ownership.

## Input examples
```json
{"role": "user", "content": "Hello team. LumaDesk 2 has not arrived, order number 721743. Third time I write to you! How do we continue?"}
```

## Expected outputs
```json
{"product": "LumaDesk 2", "issue": "delivery", "urgency": "high", "refund_requested": false, "order_number": "721743"}
```
**Limit to pass** for the best system: at least 98% valid JSON with the right keys and at least 90% completely correct answers. This is a target set by the author. The data is generated from patterns, so a tuned model can reach nearly 100%, and real data would be more difficult. Say this in your report.

## Test cases
| Test | Expected |
|---|---|
| Output with text around the JSON | Counts as invalid |
| `"refund_requested": "false"` (text) | Field is wrong |
| Missing order number | `null`, not an empty text |
| Merged and unmerged model, ten inputs | Same answers with greedy decoding |

## Edge cases
- Message without a wish of the customer
- Product name in the middle of the sentence
- Overfitting: validation loss rises after the first epoch

## Validation
```text
python validation/check.py outputs/short_prompt.jsonl outputs/few_shot.jsonl outputs/adapter.jsonl
```

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Experimental method | 35 | 3 | Criteria first, fair baselines, one change at a time |
| Data and training correctness | 25 | 2 | Masking proven, smoke test, stored configuration |
| Results with uncertainty | 20 | 2 | Intervals, error analysis, regression tests |
| Decision | 20 | 2 | Clear recommendation including cost and maintenance |

## Stretch goals
- Show quality against number of training examples
- Serve the adapter with vLLM and measure throughput
- Write 30 realistic messages of your own and compare the quality with the generated data

## Interview discussion points
- Would a better prompt or constrained output have been enough?
- How do you know that the model did not learn the patterns of your generator?
- What exactly is stored in the adapter, and what is needed to use it in a year?
- How did the behaviour outside the task change?

## Completion checklist
- [ ] Hypothesis and criteria written before training
- [ ] Three systems measured with the same script
- [ ] Masked training example in the report
- [ ] General and refusal questions compared before and after
- [ ] Decision with cost of ownership, even if the result is negative
