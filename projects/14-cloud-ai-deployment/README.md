# Project 14 — Cloud-Deployed RAG Application

| | |
|---|---|
| Skill level | Advanced |
| Skills covered | Cloud architecture, Terraform, identity, private networking, CI/CD with evaluation, cost, recovery |
| Prerequisites | Module 15, Projects 08, 09 and 13 |
| Type | Substantial project |

## Real-world problem
The handbook assistant from Project 08 runs on your computer. Now 200 employees should use it. It must be secure, observable, affordable and recoverable, and every change must pass the evaluation before it reaches users.

## Requirements
### Functional requirements
1. Deploy the application to AWS, Azure or Google Cloud with a managed container service, managed PostgreSQL or another vector store, object storage, a managed model service and a secret store.
2. Describe everything in Terraform with two environments, `test` and `prod`.
3. Use identities of the workload instead of stored keys for cloud services.
4. Documents are ingested when a file is uploaded to object storage, through a queue with a dead-letter queue.
5. `POST /ask` requires a login token. The groups of the user decide which documents are searched.
6. The pipeline builds, scans and tests, deploys to `test`, runs the evaluation from Project 09, and releases to `prod` in steps after approval.
7. Each response names the `release`, which identifies image, prompt, model and index.
8. Budget alert, quota alert and error alert are active and were triggered once as a test.

### Non-functional requirements
- Database and storage cannot be reached from the internet.
- Rollback within 15 minutes, recovery from code and backup within 4 hours.
- A cost estimate before the start and a comparison with the real cost after one week. The test environment can be switched off.

## Suggested architecture
```mermaid
flowchart TB
  U[employee] --> ID[identity provider] --> GW[gateway + TLS]
  subgraph Private network
    GW --> API[container service: API]
    API --> DB[(PostgreSQL + pgvector)]
    API --> LLM[managed model through private endpoint]
    OS[(object storage)] --> Q[[queue]] --> W[ingestion worker] --> DB
    Q --> DLQ[[dead-letter queue]]
    API & W --> OBS[logs, metrics, traces]
  end
  GH[CI/CD with federated identity] --> REG[registry] --> API
  GH --> EV[evaluation gate]
```

| Role | AWS | Azure | Google Cloud |
|---|---|---|---|
| Containers | ECS on Fargate | Container Apps | Cloud Run |
| Model | Bedrock | Azure AI Foundry | Vertex AI |
| Database | RDS PostgreSQL | PostgreSQL Flexible Server | Cloud SQL |
| Storage and events | S3, SQS | Blob Storage, Service Bus | Cloud Storage, Pub/Sub |
| Secrets | Secrets Manager | Key Vault | Secret Manager |

## Suggested technology stack
Terraform, Docker, GitHub Actions, one cloud, OpenTelemetry, your code from Projects 08, 09 and 13.

## Folder structure
```text
handbook-cloud/
├── app/                    # API and worker
├── infra/
│   ├── modules/{network,data,app,ops}/
│   └── environments/{test,prod}/
├── evaluation/
├── docs/{architecture,threat-model,runbook,cost}.md
└── .github/workflows/{ci,deploy}.yml
```

## Implementation steps
1. Fill in `templates/cost-estimate.csv` and set a budget alert **before** you create anything.
2. Draw the architecture with trust boundaries, and write the threat model.
3. Create network, storage, database and identity with Terraform. Keep long-lived data in its own state.
4. Deploy a hello-world container, and prove private access and identity.
5. Deploy the API and the worker. Ingest the 13 handbook documents through the queue.
6. Connect the login. Create two test users: one in `all`, one in `all` and `people`.
7. Build the pipeline with federated identity and the evaluation gate. Show a blocked release.
8. Create dashboards and alerts, and trigger each alert once.
9. Practise rollback and recovery with a stopwatch.
10. Compare the real cost with the estimate and switch off what you do not need.

## Input examples
```text
POST /ask
Authorization: Bearer <token of a test user>

{"question": "How many days do customers have to return unused goods?"}
```

## Expected outputs
```json
{"answer": "Customers can return unused goods within 45 days of delivery.", "abstained": false,
 "citations": [{"doc": "returns-policy-2026", "quote": "return unused goods within 45 days of delivery"}], "release": "2027.06.3"}
```

## Test cases
| Test | Expected |
|---|---|
| Request without a token | 401 or 403 |
| Salary question as normal user, then as `people`, then again as normal user | Abstention, answer, abstention |
| Upload of a changed document | New answer within five minutes, old text gone |
| Broken file | Message in the dead-letter queue and an alert |
| Database address from your computer | No connection |
| Release that lowers the evaluation below the limit | Pipeline stops before `prod` |

## Edge cases
- The same storage event arrives twice
- Model quota is exceeded
- A certificate or token expires
- Terraform wants to replace the database

## Validation
```text
python validation/smoke_test.py https://your-app.example --token-all <token> --token-people <token>
```
Then fill in `templates/evidence.md`. A requirement without evidence counts as not fulfilled.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Working, reproducible environment | 25 | 3 | Created from code, smoke test passes |
| Security | 25 | 3 | Identity, private data, tested permissions, threat model |
| Delivery with evaluation | 20 | 2 | Blocked and successful release shown |
| Operation | 20 | 2 | Alerts tested, rollback and recovery measured |
| Cost control | 10 | 2 | Estimate compared with reality |

## Stretch goals
- Move one component to a second cloud and document the effort
- Automatic canary with rollback by metrics
- Temporary environment for each pull request

## Interview discussion points
- Which permission does each component have, and why exactly this one?
- What is the most expensive part when nobody uses the system?
- Show the way of a document from upload to answer, including failures.
- What would you change for 20,000 employees?

## Completion checklist
- [ ] Smoke test passes against `prod`
- [ ] `templates/evidence.md` is completely filled in
- [ ] Both environments come from the same modules
- [ ] No long-lived cloud keys in repository, image or pipeline
- [ ] Budget, quota and error alerts triggered in a test
- [ ] Rollback and recovery times measured
- [ ] Unused resources removed after the project
