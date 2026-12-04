# Validation answers — Module 13: AI Evaluation and Quality Engineering

Answer first, then compare. Your wording may differ. What counts is that the same facts and reasons appear, and that tasks give the same result.

## 1. Thinking in evaluations

### Traditional testing vs AI testing

1. *Explain:* Why is one passing example no evidence of quality for an LLM feature?

   **Expected:** The output varies between runs and inputs. You need a rate over representative cases and repetitions with its uncertainty.

2. *Do:* List the deterministic parts of a RAG system that deserve ordinary unit tests.

   **Expected:** Parsing, chunking, ids, permission filters, prompt assembly, citation verification, token budgets, retries and cost accounting.

### Error analysis

1. *Explain:* Why start with error analysis instead of a list of standard metrics?

   **Expected:** Generic metrics may not measure what goes wrong in your product. Failure types observed in real outputs tell you which checks matter.

2. *Do:* Read 30 outputs, write one short note per failure and group the notes into at most six types.

   **Expected:** You have a table with counts and one proposed check per frequent type.

## 2. Datasets and ground truth

### Golden datasets

1. *Explain:* What is the difference between a representative and a challenging evaluation set?

   **Expected:** The representative set estimates real-world performance. The challenging set concentrates difficult and risky cases to find weaknesses. Mixing them gives a number that means neither.

2. *Do:* Calculate raw agreement and Cohen's kappa for two annotators who agree on 80 of 100 binary labels with 50/50 label shares.

   **Expected:** Agreement is 0.80, chance agreement 0.50, and kappa (0.8 − 0.5) / 0.5 = 0.6.

## 3. Metrics

### Text and extraction metrics

1. *Explain:* Why can embedding similarity rate a wrong answer highly?

   **Expected:** "The limit is 20 MB" and "The limit is 50 MB" are almost identical in wording and topic. Similarity does not measure factual agreement.

2. *Do:* Calculate token F1 between "thirty days after delivery" and "within thirty days".

   **Expected:** Two shared tokens; precision 2/3 and recall 2/4 (prediction "within thirty days"); F1 ≈ 0.571.

### RAG evaluation

1. *Explain:* Faithfulness is 0.97 and answer correctness is 0.55. What does it mean?

   **Expected:** Answers agree with the retrieved context, but the context is wrong, incomplete or outdated. Work on content and retrieval.

2. *Do:* For an answer with five claims of which four are supported by the context, compute faithfulness.

   **Expected:** 4/5 = 0.8.

### Agent evaluation metrics

1. *Explain:* Why report success over k repeated runs?

   **Expected:** An agent that succeeds in 80% of single runs may solve only a third of the tasks every time. Consistency decides whether people can rely on it.

2. *Do:* With independent runs at 90% success, how likely are four successes in a row?

   **Expected:** 0.9⁴ ≈ 66%.

## 4. Human and model judges

### Human evaluation

1. *Explain:* Why are clear pass-or-fail criteria often better than a 1–10 scale?

   **Expected:** They force a decision about what is acceptable, give higher agreement and lead directly to action. A "7" means different things to different people.

2. *Do:* Write a three-criterion rubric with an example for pass and fail for a support answer.

   **Expected:** Two people who use it independently agree on at least 8 of 10 answers.

### LLM-as-a-judge

1. *Explain:* How do you validate an LLM judge?

   **Expected:** Label a sample by hand, split it into a part for developing the judge prompt and an untouched part, and report agreement, separately for good and bad outputs.

2. *Do:* Show position bias: compare A with B and then B with A for 20 pairs.

   **Expected:** Count how often the verdict changes with the order. Use both orders and average, or treat contradictory results as a tie.

## 5. Comparing and gating

### Regression tests and comparison

1. *Explain:* The average is unchanged after a prompt update. Why might you still reject it?

   **Expected:** Improvements in easy cases can hide regressions in critical cases or an important slice. Look at cases that changed and at the zero-tolerance set.

2. *Do:* Write a gate: critical cases 100%, overall drop at most 2 points, p95 latency at most +10%.

   **Expected:** A command returns a non-zero exit code and prints which rule failed.

### Adversarial and safety evaluation

1. *Explain:* Why measure over-refusal together with unsafe answers?

   **Expected:** A system that refuses everything has a perfect safety score and no use. Both rates are needed to see the trade-off.

2. *Do:* Create ten pairs of inputs that differ only in name or gender and compare the results.

   **Expected:** Differences in score or tone are listed and judged for relevance.

## 6. Continuous evaluation

### Pipelines and tools

1. *Explain:* What do evaluation frameworks not decide for you?

   **Expected:** What good means in your product, which cases matter, whether the judge agrees with your experts, and where the release threshold lies.

2. *Do:* Run the same 20 cases with your own runner and with one framework and compare the results.

   **Expected:** Differences are explained by prompt, model or definition of the metric.

### Online evaluation

1. *Explain:* Why are thumbs-up rates alone a weak quality signal?

   **Expected:** Few users vote, and they are not representative. They reward pleasant answers, even if wrong. Combine them with behaviour, sampled review and outcomes.

2. *Do:* Design an alert for falling quality without exact answers.

   **Expected:** For example: sampled judge pass rate under 90% for three hours, or a doubled rate of "no answer", linked to example traces.
