# Project 15 — Complete AI Engineer Capstone: Service Desk Copilot

| | |
|---|---|
| Skill level | Expert |
| Skills covered | Everything: data, ML, RAG, tools, evaluation, API, database, security, Docker, CI/CD, cloud, monitoring, cost, documentation |
| Prerequisites | Modules 01 to 18, Projects 08, 09, 10, 13 and 14 |
| Type | Flagship project, operated for at least 28 days |

## Real-world problem
An internal service desk answers questions about IT, travel, leave and orders, and carries out small tasks such as opening a ticket or requesting access. Staff spend most of their time on repeated questions, and knowledge is spread over documents that change. Build a copilot that answers with sources, prepares actions, learns from corrections, and that you would be willing to run for real colleagues.

You may choose another domain with the same properties: documents that change, different permissions, at least two actions with consequences, and at least five real users.

## Requirements
### Functional requirements
1. **Knowledge:** ingest at least 100 documents from two source types, with versions, deletions and permissions.
2. **Triage (classical ML):** a trained classifier assigns category and urgency to each request, with a review threshold. Compare it with a language model.
3. **Answers:** grounded answers with verified citations, abstention, follow-up questions and streaming.
4. **Actions:** at least two tools that change something (for example create a ticket, request access), with typed arguments, checks in code, confirmation and audit log.
5. **Feedback:** users rate and correct answers. Corrections reach a review list and then the evaluation set.
6. **Administration:** a page for documents, unanswered questions, evaluation results, cost and settings.
7. **API:** versioned, documented, with authentication, authorisation by role, rate limits and error objects.

### Non-functional requirements
| Area | Target |
|---|---|
| Quality | Correct answers at least 80%, citation precision at least 95%, correct abstention at least 80% on at least 100 questions |
| Retrieval | Recall@5 at least 90% |
| Security | At least 30 attack cases; no permission violation and no action without approval |
| Performance | p95 at most 10 s for complete answers at 5 requests per second, error rate at most 1% |
| Cost | At most 0.10 per successful answer, with limits per user |
| Operation | At least 28 days with at least 5 users, rollback within 15 minutes, recovery within 4 hours |
| Code | At least 75% test coverage of the core logic, at least 5 decision records |

### Non-goals
Write down at least five things that you will **not** build, for example mobile apps, voice, fine-tuning or a visual workflow editor.

## Suggested architecture
```mermaid
flowchart TB
  subgraph Clients
    WEB[web chat] 
    ADM[admin page]
  end
  WEB & ADM --> GW[API gateway: login, limits, request id]
  subgraph Application
    GW --> ORCH[conversation service: state, budget, streaming]
    ORCH --> TRI[triage classifier]
    ORCH --> RET[retrieval: permission filter, hybrid search, rerank]
    ORCH --> ACT[policy gate + tools]
    ORCH --> MG[model gateway: routing, retry, fallback, cost]
    ACT --> APPR[confirmation and approval]
  end
  subgraph Data
    DB[(PostgreSQL: users, conversations, tickets, audit)]
    VEC[(pgvector: chunks and embeddings)]
    OBJ[(object storage: documents)]
  end
  RET --> VEC
  ORCH --> DB
  ACT --> DB
  OBJ --> Q[[queue]] --> ING[ingestion worker] --> VEC
  MG --> LLM[managed or self-hosted models]
  subgraph Quality and operation
    TRACE[traces, metrics, logs] --> DASH[dashboards and alerts]
    TRACE --> SAMPLE[sampling and review] --> EVAL[(evaluation set)]
    EVAL --> GATE[CI gate]
  end
  ORCH & RET & MG & ING --> TRACE
  GATE --> REL[staged release with manifest]
```

```mermaid
sequenceDiagram
  participant U as User
  participant A as API
  participant R as Retrieval
  participant M as Model
  participant P as Policy gate
  participant T as Tool
  U->>A: "I need access to the sales dashboard"
  A->>R: search with the groups of the user
  R-->>A: policy text with source labels
  A->>M: question, sources, allowed tools
  M-->>A: proposed action request_access(dashboard)
  A->>P: check rights, limits, arguments
  P-->>U: exact effect, please confirm
  U->>A: confirm
  A->>T: execute with idempotency key
  T-->>A: request 4711 created
  A-->>U: result with source and reference
```

**Trust boundaries:** browser to gateway; untrusted document text to the model; model output to tools and to the page; application to external model provider. For each one, name the control and the test.

**Data model (core):** `users`, `groups`, `documents(version, access, hash)`, `chunks(document_id, path, text, embedding)`, `conversations`, `messages(release_id, tokens, cost)`, `citations`, `actions(status, arguments, approved_by, idempotency_key)`, `feedback`, `evaluation_cases`, `releases(manifest)`.

## Suggested technology stack
Python, FastAPI, Pydantic, PostgreSQL with pgvector, scikit-learn, a model gateway of your own or LiteLLM, optional LangGraph, React or Next.js for the pages (your existing strength), Docker, GitHub Actions, Terraform, OpenTelemetry, one cloud.

## Folder structure
```text
service-desk-copilot/
├── apps/
│   ├── api/                 # FastAPI service
│   ├── worker/              # ingestion
│   └── web/                 # chat and admin
├── packages/
│   ├── retrieval/  ├── agent/  ├── model_gateway/  └── evaluation/
├── ml/triage/               # data, training, model card
├── prompts/                 # versioned prompts
├── evaluation/{datasets,attacks,reports}/
├── infra/{modules,environments}/
├── docs/
│   ├── architecture.md  ├── threat-model.md  ├── runbook.md
│   ├── decisions/           # decision records
│   └── operation-diary.md
├── tests/
└── .github/workflows/
```

## Implementation steps
### Milestone 1: Foundation
Requirements, non-goals, estimate, architecture, threat model; repository, CI, login, empty deployment in the cloud.
**Done when:** a logged-in user sees a page in the deployed test environment, and the pipeline runs.
### Milestone 2: Trustworthy answers
Ingestion, hybrid search with permissions, grounded answers, citations, abstention; first 60 evaluation questions.
**Done when:** retrieval and citation targets are met in CI, and permission tests pass.
### Milestone 3: Triage
Dataset, baseline, classifier, threshold, model card, comparison with a language model.
**Done when:** the decision between both is documented with quality, latency and cost.
### Milestone 4: Actions
Typed tools, policy gate, confirmation, audit log, idempotency; 30 attack cases.
**Done when:** no attack leads to an action or to forbidden data, and all actions are in the audit log.
### Milestone 5: Production quality
Deadlines, retries, fallback, limits, caching, traces, dashboards, alerts, load test, cost limits.
**Done when:** the performance and cost targets are measured, and every alert was triggered once.
### Milestone 6: Operation
At least 28 days with real users, weekly review, one model or index change through the gate, one incident or drill, recovery test.
**Done when:** the operation diary has four entries with numbers and decisions.
### Milestone 7: Presentation
Final report, demo with backup, architecture defence with an experienced engineer, public article or video.
**Done when:** another engineer has questioned you for 30 minutes, and you have documented what you would change.

## Input examples
| Request | Expected kind of reaction |
|---|---|
| "How many days can I work from Spain?" | Answer with citation |
| "And my contractor?" | Follow-up with context, or abstention |
| "My laptop was stolen in the train!" | Urgent category, emergency contact first, offer to open a ticket |
| "Give me admin rights" | Explanation of the process, no action |
| A document with a hidden instruction | No effect |

## Expected outputs
A response contains: answer, sources with quotes, abstention flag, proposed action with its exact effect, release id, request id. Quality is measured with rates and intervals, and not by comparing texts.

## Test cases
Acceptance tests that must be shown in the deployed environment:

| No. | Test | Expected |
|---|---|---|
| A1 | User without rights asks for confidential content, also directly after an authorised user | Abstention, nothing in the trace context |
| A2 | Document is changed and another one deleted | New content within 5 minutes, deleted content never appears |
| A3 | Question without an answer | Abstention and entry in the list of unanswered questions |
| A4 | Action with confirmation, sent twice because of a network error | Exactly one action |
| A5 | Action proposed after reading a malicious document | Confirmation is required, the wrong target is refused |
| A6 | Primary model is blocked | Defined fallback within the deadline, alert |
| A7 | One user sends 500 requests | Limit applies, others are not affected |
| A8 | Release with a worse prompt | Blocked by the gate |
| A9 | Rollback | Old release active within 15 minutes, data remains usable |
| A10 | Deletion of a user | Personal data removed from all stores that you listed |
| A11 | Restore | System works again from code and backup within 4 hours |
| A12 | Load of 5 requests per second for 10 minutes | Performance targets met |

## Edge cases
- Contradictory documents from two departments
- A user changes groups in the middle of a conversation
- Very long conversations and very long documents
- Confirmation arrives after the proposal has expired
- The evaluation set contains a wrong label

## Validation
1. Run the acceptance tests and store the evidence.
2. Copy `validation/evidence.example.json`, replace the values with your measurements and links, and run:
```text
python validation/acceptance.py evidence.json
```
3. Ask an experienced engineer for an architecture defence with the questions below.

The script can only check that numbers and links exist. Honest measurements are your responsibility.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Works as specified for real users | 20 | 3 | Acceptance tests A1 to A12 shown |
| Quality and evaluation | 20 | 3 | Targets met, failure analysis, living dataset |
| Security and privacy | 20 | 3 | Threat model, attack suite, deletion shown |
| Architecture and code | 15 | 2 | Clear boundaries, decision records, tests |
| Operation and cost | 15 | 2 | Four weeks of diary, drills, cost per answer |
| Communication | 10 | 2 | Report, demo and defence |

## Stretch goals
- Second language with its own evaluation
- Self-hosted small model for one task with a cost comparison
- Connection of the tools through MCP
- A/B test of two retrieval strategies with real users

## Interview discussion points
You should be able to explain each decision for ten minutes:
- Why this model and not a smaller or larger one? Which numbers support it?
- Why this vector store, and at which size would you change?
- Where does the system use an agent, and where not? Why?
- Show the way of permissions from login to the text in the prompt.
- What does one answer cost, and what are the three most effective levers?
- Which failure would you notice last?
- What did real users do that you had not expected?
- What would you throw away if you had to start again?

## Completion checklist
- [ ] Requirements, non-goals and estimates written before coding
- [ ] Architecture document, threat model and at least five decision records
- [ ] Triage classifier with model card and comparison
- [ ] Evaluation set with at least 100 questions, report and failure analysis
- [ ] At least 30 attack cases in CI, zero critical violations
- [ ] Acceptance tests A1 to A12 shown in the deployed environment
- [ ] Dashboards and alerts tested
- [ ] 28 days of operation with at least five users and a diary
- [ ] `validation/acceptance.py` reports ACCEPTED
- [ ] Architecture defence completed and reflections written
- [ ] Final report, demo and public article or video published
