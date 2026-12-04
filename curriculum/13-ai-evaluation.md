# Module 13 — AI Evaluation and Quality Engineering

Replace "it looks good" with evidence. Build datasets, metrics, calibrated judges, regression gates and online monitoring for classifiers, RAG systems and agents.

**Stage:** AI Application Engineer · **Milestone:** You can tell a team whether a change made an AI system better, by how much, for whom, and with what confidence.

## Learning objectives

- Explain how testing probabilistic systems differs from traditional software testing
- Build golden datasets with ground truth, edge cases and version history
- Select metrics for extraction, RAG, open text and agents, and know what each one misses
- Calibrate LLM judges against people and recognise their biases
- Run prompt and model comparisons with uncertainty
- Integrate evaluation into CI, release decisions and production monitoring

## Prerequisites

- Modules 08, 09 and 11: you need systems worth evaluating
- Module 02: confidence intervals and paired comparison

## What changes for a software engineer

**You can reuse:**

- Test pyramids, fixtures, CI gates and regression culture remain valid for all deterministic parts
- Service-level objectives extend to quality objectives

**You need to extend:**

- The oracle is often a person or a rubric, not an equality check
- A test suite estimates a rate; passing is a threshold decision
- The evaluation system itself needs validation

## Topic hierarchy

Labels: **Core** (needed by everyone), **Important** (needed in most roles), **Prerequisite**, **Advanced** and **Optional** (never block completion). A label after a learning point overrides the label of its topic.

### 1. Thinking in evaluations

*If you cannot measure it, every change is a gamble.*

#### Traditional testing vs AI testing `Core`

- [ ] Traditional software testing vs AI testing
- [ ] Deterministic vs probabilistic output
- [ ] What remains unit-testable
- [ ] Evaluation pyramid: code checks, model-graded, human
- [ ] Offline and online evaluation
- [ ] Error analysis first
- [ ] Defining "good" with stakeholders
- [ ] Quality dimensions
- [ ] Guard metrics
- [ ] Evaluation-driven development
- [ ] Cost of evaluation

**Validate yourself:**

1. *Explain:* Why is one passing example no evidence of quality for an LLM feature?
2. *Do:* List the deterministic parts of a RAG system that deserve ordinary unit tests.

#### Error analysis `Core`

- [ ] Reading outputs before choosing metrics
- [ ] Open coding of failures
- [ ] Grouping into a taxonomy
- [ ] Counting and prioritising
- [ ] From failure type to metric
- [ ] Repeating after each change
- [ ] Involving domain experts

**Validate yourself:**

1. *Explain:* Why start with error analysis instead of a list of standard metrics?
2. *Do:* Read 30 outputs, write one short note per failure and group the notes into at most six types.

### 2. Datasets and ground truth

*The evaluation set is the most valuable asset of an AI product. Models and prompts will be replaced.*

#### Golden datasets `Core`

- [ ] Test datasets
- [ ] Golden datasets
- [ ] Ground truth
- [ ] Sources: logs, experts, incidents, synthetic
- [ ] Representative vs challenging sets
- [ ] Slices by user, language and difficulty
- [ ] Expected behaviour instead of exact text
- [ ] Unanswerable and adversarial cases
- [ ] Labelling guidelines
- [ ] Agreement between annotators
- [ ] Dataset size and precision
- [ ] Versioning and change log
- [ ] Avoiding contamination
- [ ] Refreshing with production data
- [ ] Privacy of test data

**Validate yourself:**

1. *Explain:* What is the difference between a representative and a challenging evaluation set?
2. *Do:* Calculate raw agreement and Cohen's kappa for two annotators who agree on 80 of 100 binary labels with 50/50 label shares.

### 3. Metrics

*Each metric answers one question. Combine a few, and name what they do not cover.*

#### Text and extraction metrics `Core`

- [ ] Accuracy
- [ ] Exact and normalised match
- [ ] Field-level precision and recall
- [ ] Token F1
- [ ] Numeric tolerance
- [ ] Semantic similarity and its traps
- [ ] BLEU and ROUGE (awareness) `Important`
- [ ] Code execution as a metric
- [ ] Schema validity
- [ ] Length, style and forbidden content checks
- [ ] Latency and cost as metrics

**Validate yourself:**

1. *Explain:* Why can embedding similarity rate a wrong answer highly?
2. *Do:* Calculate token F1 between "thirty days after delivery" and "within thirty days".

#### RAG evaluation `Core`

- [ ] RAG evaluation
- [ ] Faithfulness
- [ ] Relevance of the answer
- [ ] Context precision
- [ ] Context recall
- [ ] Answer correctness
- [ ] Hallucination evaluation
- [ ] Citation precision and recall
- [ ] Abstention quality
- [ ] Component vs end-to-end evaluation
- [ ] Ragas: metrics and required inputs
- [ ] Interpreting combinations of scores

**Validate yourself:**

1. *Explain:* Faithfulness is 0.97 and answer correctness is 0.55. What does it mean?
2. *Do:* For an answer with five claims of which four are supported by the context, compute faithfulness.

#### Agent evaluation metrics `Important`

- [ ] Task success by end state
- [ ] Trajectory quality
- [ ] Tool selection accuracy
- [ ] Argument correctness
- [ ] Steps, cost and time per success
- [ ] Consistency over repeated runs
- [ ] Safety violations
- [ ] Recovery from injected errors
- [ ] Simulated users `Advanced`

**Validate yourself:**

1. *Explain:* Why report success over k repeated runs?
2. *Do:* With independent runs at 90% success, how likely are four successes in a row?

### 4. Human and model judges

*Judges are measurement instruments. Calibrate them before you trust the reading.*

#### Human evaluation `Core`

- [ ] Human evaluation
- [ ] Rubrics with anchored levels
- [ ] Pass or fail vs scales
- [ ] Pairwise preference
- [ ] Blind and randomised order
- [ ] Expert vs crowd
- [ ] Sample size
- [ ] Fatigue and drift
- [ ] Disagreement as information
- [ ] Using reviewers' time well

**Validate yourself:**

1. *Explain:* Why are clear pass-or-fail criteria often better than a 1–10 scale?
2. *Do:* Write a three-criterion rubric with an example for pass and fail for a support answer.

#### LLM-as-a-judge `Core`

- [ ] LLM-as-a-judge limitations
- [ ] Judge prompts with one criterion
- [ ] Reasoning before the verdict
- [ ] Reference-based vs reference-free
- [ ] Position bias
- [ ] Length bias
- [ ] Self-preference
- [ ] Leniency
- [ ] Calibration with human labels
- [ ] True positive and true negative rate of a judge
- [ ] Versioning the judge
- [ ] Cost control with sampling
- [ ] When code checks are better

**Validate yourself:**

1. *Explain:* How do you validate an LLM judge?
2. *Do:* Show position bias: compare A with B and then B with A for 20 pairs.

### 5. Comparing and gating

*Decisions need thresholds that were agreed before anyone saw the result.*

#### Regression tests and comparison `Core`

- [ ] Prompt regression tests
- [ ] Model comparison
- [ ] Benchmarking
- [ ] Public benchmarks and contamination
- [ ] Paired design
- [ ] Confidence intervals and minimum detectable effect
- [ ] Per-slice comparison
- [ ] Improved and worsened lists
- [ ] Critical cases with zero tolerance
- [ ] Pass thresholds
- [ ] Flaky cases and repetitions
- [ ] CI subset vs nightly run

**Validate yourself:**

1. *Explain:* The average is unchanged after a prompt update. Why might you still reject it?
2. *Do:* Write a gate: critical cases 100%, overall drop at most 2 points, p95 latency at most +10%.

#### Adversarial and safety evaluation `Core`

- [ ] Adversarial tests
- [ ] Safety evaluation
- [ ] Red teaming
- [ ] Injection and jailbreak suites
- [ ] Sensitive topics and over-refusal
- [ ] Bias tests with paired inputs
- [ ] Privacy leakage tests
- [ ] Robustness to typos and languages
- [ ] Measuring attack success rate
- [ ] Reporting without false certainty

**Validate yourself:**

1. *Explain:* Why measure over-refusal together with unsafe answers?
2. *Do:* Create ten pairs of inputs that differ only in name or gender and compare the results.

### 6. Continuous evaluation

*Quality is a property of the running system, not of a release.*

#### Pipelines and tools `Core`

- [ ] Evaluation pipelines
- [ ] Continuous evaluation
- [ ] Datasets, runners, scorers and reports as components
- [ ] Caching model outputs
- [ ] Reproducible runs
- [ ] Ragas, DeepEval and similar tools: what they automate
- [ ] MLflow, promptfoo, Langfuse and platform tools (awareness) `Important`
- [ ] Own code vs tool
- [ ] Storing results for trends
- [ ] Budget and parallelism

**Validate yourself:**

1. *Explain:* What do evaluation frameworks not decide for you?
2. *Do:* Run the same 20 cases with your own runner and with one framework and compare the results.

#### Online evaluation `Important`

- [ ] Sampling production traffic
- [ ] Online quality scores
- [ ] Implicit signals: retries, edits, abandonment
- [ ] Explicit feedback and its bias
- [ ] A/B tests for AI features
- [ ] Interleaving for ranking `Advanced`
- [ ] Alerts on quality
- [ ] Closing the loop: from trace to test case
- [ ] Privacy in sampled data
- [ ] Quality objectives and error budgets

**Validate yourself:**

1. *Explain:* Why are thumbs-up rates alone a weak quality signal?
2. *Do:* Design an alert for falling quality without exact answers.

## Practical exercises

- Write 40 evaluation cases for one feature, including 10 that should be refused or escalated
- Label 50 outputs yourself, have a model judge label them too, and calculate the agreement
- Add a quality gate to a CI pipeline and demonstrate that it blocks a harmful prompt change
- Turn one production complaint into a permanent regression case
- Build Project 09 (RAG Evaluation System)

## Assessments

- Multiple choice (19 questions): `assessments/mcq/13-ai-evaluation.md`
- Interview questions (10): `assessments/interview/13-ai-evaluation.md`
- Practical tasks (8, including 3 coding challenges with tests): `assessments/coding/13-ai-evaluation.md`
- Answers to the validation tasks above: `assessments/answer-keys/validation/13-ai-evaluation.md`

## Related projects

- Project 09 — RAG Evaluation System: `projects/09-rag-evaluation/README.md`

## Completion criteria

- [ ] All 128 required learning points are marked as learned (Core, Important and Prerequisite)
- [ ] All 24 validation tasks of required topics are confirmed
- [ ] Module exam passed with at least 80% (adjustable in the settings)
- [ ] At least 4 of 8 practical exercises are completed
- [ ] At least 5 of 10 interview questions are rated "confident"

**Milestone achievement:** You can tell a team whether a change made an AI system better, by how much, for whom, and with what confidence.
