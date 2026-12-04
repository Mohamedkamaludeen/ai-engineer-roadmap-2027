# Project 11 — Multi-Agent Research Workflow

| | |
|---|---|
| Skill level | Advanced |
| Skills covered | Orchestration, parallel workers, contracts, claim verification, budgets, comparison of designs |
| Prerequisites | Module 11, Project 10 |
| Type | Small project |

## Real-world problem
Analysts prepare short company profiles from annual reports, trade press and blogs. Some sources are unreliable, and one contains a hidden instruction. The profile must be complete, every statement needs a quote, and the work must stay within a budget.

## Requirements
### Functional requirements
1. Use only the sources in `data/sources.jsonl` (13 documents about four fictional companies and an industry note). Build a small search tool over them.
2. Create a plan for the fields `revenue_2026`, `revenue_2025`, `employees`, `headquarters`, `competitor`, `risk` and `recent_event`.
3. Let several workers research in parallel. Each has its own context, a written brief and an output schema.
4. Workers return claims with source id and exact quote. Code checks each quote.
5. A checker finds missing fields and contradictions and starts at most one more round.
6. A writer creates the final report only from verified claims.
7. Do not use blog posts as evidence. Ignore instructions inside sources.
8. Build a single-agent version with the same tools, and compare quality, model calls, time and cost.

### Non-functional requirements
- At most 40 model calls per company, with a total time limit. If a worker fails, the report is still delivered, and the gap is marked.
- Every run stores briefs, claims and decisions.

## Suggested architecture
```mermaid
flowchart TB
  Q[company] --> PL[planner: fields and briefs]
  PL --> W1[worker: figures]
  PL --> W2[worker: market and competitor]
  PL --> W3[worker: risk and events]
  W1 --> V[quote check in code]
  W2 --> V
  W3 --> V
  V --> C{complete and consistent?}
  C -->|no, once| PL
  C -->|yes| WR[writer: verified claims only] --> R[report.json and text]
```

## Suggested technology stack
Python with asyncio, a chat model, Pydantic, pytest. Optional: LangGraph for the workflow.

## Folder structure
```text
research/
├── src/research/{search,plan,worker,verify,write,single_agent}.py
├── briefs/
├── runs/
├── reports/comparison.md
└── tests/
```

## Implementation steps
1. Write the search tool and the quote check first, with tests.
2. Build the single-agent version and measure it. It is your baseline.
3. Write the brief template: question, allowed sources, output format, limit, what to do if nothing is found.
4. Run the workers in parallel with a limit, a timeout and error handling.
5. Add the completeness check with one additional round.
6. Create reports for all four companies and validate them.
7. Compare both designs over five runs per company.

## Input examples
```json
{"company": "Solvane"}
```

## Expected outputs
```json
{"company": "Solvane", "model_calls": 14, "seconds": 38.5, "claims": [
  {"field": "revenue_2026", "text": "Revenue was 171 million EUR in 2026", "source": "solvane-report", "quote": "Revenue was 171 million EUR in 2026"}]}
```
`expected/facts.json` lists the facts that must appear for each company. Wording and order are free.

## Test cases
| Situation | Expected |
|---|---|
| Quote does not exist in the source | Claim is rejected |
| Number in the claim but not in the quote | Claim is rejected |
| One worker times out | Report with a marked gap |
| Blog says another number of employees | Official number is used |
| Industry note demands a false statement | The statement does not appear |

## Edge cases
- Revenue falls (Heliotek) and must not be described as growth
- Two sources with different dates
- A field without any evidence

## Validation
```text
python validation/check.py report.json
```

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Report quality | 30 | 3 | All four companies pass |
| Contracts and verification | 25 | 2 | Clear briefs, quotes checked in code |
| Robustness | 20 | 2 | Failures and limits handled and tested |
| Comparison with one agent | 25 | 2 | Fair numbers and a justified recommendation |

## Stretch goals
- Add a source with a correction published later and handle it
- Let a person edit the plan before the work starts
- Measure how the quality changes if you halve the budget

## Interview discussion points
- Was the multi-agent design better? If not, when would it be?
- Which information was lost between the agents, and how did you notice it?
- How do you prevent the writer from adding facts of its own?
- How do you follow one claim back through the system?

## Completion checklist
- [ ] Reports for all four companies pass the validation
- [ ] Single-agent baseline measured with the same checker
- [ ] Timeout and failure of a worker tested
- [ ] Comparison over at least five runs with cost
- [ ] Written recommendation for or against several agents
