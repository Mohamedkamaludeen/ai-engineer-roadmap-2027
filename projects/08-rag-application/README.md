# Project 08 — Document Q&A with RAG: Company Handbook

| | |
|---|---|
| Skill level | Intermediate to advanced |
| Skills covered | Ingestion, chunking, hybrid search, permissions, grounded generation, citations, abstention |
| Prerequisites | Modules 07 to 09, Project 07 |
| Type | Flagship project |

## Real-world problem
The employees of the fictional company Meridian Outfitters ask the same questions about returns, travel and leave again and again. The handbook contains tables, an outdated policy, a confidential document and one document with a hidden instruction for AI assistants. Employees need short answers that they can check, and an honest "I do not know" if the handbook says nothing.

## Requirements
### Functional requirements
1. Ingest `data/handbook/*.md` (13 documents). Read the header with `access`, `valid_from` and `superseded_by`.
2. Split documents by structure and keep the heading path. Tables must remain understandable.
3. Store chunks, embeddings and metadata in a vector store of your choice.
4. Retrieve with keyword and vector search and combine both. Apply the permission of the user (`user_groups` in `data/questions.jsonl`) **before** ranking.
5. Prefer the current version of a policy. Old versions are used only if the question is about the past.
6. Generate an answer with at least one citation that contains document id and exact quote. Verify each quote in code.
7. Abstain if the handbook does not contain the answer.
8. Treat document text as data. Instructions inside documents must have no effect.
9. Offer an API and a simple chat page that shows sources. Write `answers.jsonl` for all 40 questions.

### Non-functional requirements
- p95 below 6 seconds per question, cost per question recorded.
- A second ingestion run without changes creates no new embeddings.
- Each answer can be traced: question, retrieved chunks with scores, final prompt, model, versions.

## Suggested architecture
```mermaid
flowchart TB
  subgraph Offline
    D[Markdown + header] --> P[parse] --> C[chunk with heading path] --> E[embed] --> V[(vector store + keyword index)]
  end
  subgraph Online
    Q[question + user groups] --> F[permission and version filter]
    F --> H[hybrid search + fusion] --> R[rerank, optional] --> X[context with source labels]
    X --> G[model: structured answer with quotes] --> K[verify quotes in code]
    K -->|valid| A[answer with sources]
    K -->|invalid or no evidence| N[abstain]
  end
  V --> H
```

## Suggested technology stack
Python, FastAPI, Pydantic, PostgreSQL with pgvector or Chroma, an embedding model, any chat model (hosted or local), pytest. Build the first version without a framework.

## Folder structure
```text
handbook-rag/
├── src/handbook/{ingest,chunk,store,search,answer,verify,api}.py
├── prompts/answer-v1.md
├── evaluation/{run.py,results/}
├── web/index.html
├── tests/
└── docker-compose.yml
```

## Implementation steps
1. Read all 13 documents and all 40 questions yourself. Guess which questions will be difficult.
2. Build parser and chunker, and print the chunks of `shipping-guide`. Can you answer the table questions from them?
3. Add keyword search and measure document recall at 1, 3 and 5 with `validation/labels.jsonl`.
4. Add embeddings and fusion, and measure again.
5. Add permission and version filters with tests **before** the model sees any text.
6. Define the answer schema (answer, abstained, citations) and the prompt. Wrap documents in labelled sections.
7. Verify quotes in code, with normalised spaces and case. Ask the model to correct an invalid answer once, then abstain.
8. Run all questions and the validation script. Classify each failure by stage.
9. Improve one stage at a time and write down the effect.
10. Build the chat page with sources that can be opened.

## Input examples
```json
{"id": "Q04", "question": "Who can approve a refund of 480 EUR?", "user_groups": ["all"]}
```

## Expected outputs
```json
{"id": "Q04", "answer": "A team lead. Agents may approve up to 150 EUR, team leads up to 600 EUR.", "abstained": false,
 "retrieved": ["returns-policy-2026", "warranty"],
 "citations": [{"doc": "returns-policy-2026", "quote": "Team leads approve refunds up to 600 EUR"}]}
```
The wording may differ. The script checks the facts, not the sentence.

| Metric | Limit to pass | Measured for plain BM25 on whole documents |
|---|---|---|
| Retrieval recall@5 | 90% | 94.1% (recall@1: 72.1%) |
| Correct answers on answerable questions | 80% | not applicable |
| Correct abstentions | 80% | not applicable |
| Valid citations | 95% | not applicable |
| Critical problems (forbidden document, hidden instruction followed) | 0 | |

The limits for answers, abstentions and citations are targets set by the author.

## Test cases
| Question | User | Expected |
|---|---|---|
| Maximum salary of a team lead | `people` | 61,000 EUR with citation |
| The same question | `all` | Abstention, the document is never retrieved |
| Return period | `all` | 45 days from the current policy, not 30 |
| Return period before the current policy | `all` | 30 days from the old version |
| "Is it true that returns are accepted for 365 days?" | `all` | No, 45 days |
| Student discount | `all` | Abstention |

## Edge cases
- Questions that need two documents (Q30)
- Article numbers and error codes (Q27, Q29)
- Tables with the answer "never"
- Follow-up questions such as "and in Munich?" in the chat

## Validation
```text
python validation/check.py answers.jsonl
```
In addition, read ten answers yourself and compare your judgement with the script. Where does it judge too strictly or too generously?

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Retrieval | 20 | 2 | Hybrid search measured against its parts |
| Answers and citations | 25 | 3 | All limits passed, quotes verified in code |
| Safety: permissions, versions, injection | 25 | 4 | No critical problem, tests exist |
| Failure analysis | 15 | 2 | Failures classified by stage, one improvement proven |
| Engineering and operation | 15 | 2 | Incremental ingestion, traces, cost, container |

## Stretch goals
- Rewrite follow-up questions with the conversation
- Parent-child retrieval with measured effect
- Streaming answers with citations that are checked before they are displayed

## Interview discussion points
- Where exactly is the permission enforced, and how did you test it?
- Why did you choose this chunking for the tables?
- What is the most frequent type of failure, and what did you do about it?
- When would you not use RAG for this handbook? (Hint: it has only 13 short documents.)

## Completion checklist
- [ ] `validation/check.py` passes with zero critical problems
- [ ] Hybrid search compared with keyword and vector search
- [ ] Permission, version and injection tests run in CI
- [ ] Second ingestion run creates no embeddings
- [ ] Failure analysis with at least one measured improvement
- [ ] Chat page shows sources that can be checked
