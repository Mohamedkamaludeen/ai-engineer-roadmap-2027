# Project 13 — Production AI API with FastAPI

| | |
|---|---|
| Skill level | Advanced |
| Skills covered | API design, async I/O, resilience, caching, rate limits, observability, load testing, CI |
| Prerequisites | Modules 08 and 14, Project 06 |
| Type | Substantial project |

## Real-world problem
Several product teams want to analyse texts with a language model. The provider is sometimes slow, sometimes overloaded and occasionally returns nonsense. Your API must hide this from its customers, protect the budget and make every problem visible.

## Requirements
### Functional requirements
1. `POST /v1/analyses` with `{"text": "..."}` (1 to 20,000 characters) returns `summary`, `sentiment` (positive, neutral or negative), `model`, `usage` and `request_id`.
2. Authentication with `Authorization: Bearer <key>`. Keys belong to customers. The tests use `test-key-1` and `test-key-2`.
3. At most 60 requests per minute and customer, otherwise status 429 with `Retry-After`.
4. Cache identical requests per customer for ten minutes.
5. Validate the model output with a schema. Invalid output leads to one more attempt and then to status 502.
6. One deadline for the complete request: answer within 10 seconds, even if the model hangs. Use status 503 or 504 with an error object `{"error": {"code", "message"}, "request_id"}` and no internal details.
7. A circuit breaker prevents pointless calls and recovers by itself.
8. `GET /health/live`, `GET /health/ready` and `GET /metrics` with requests, latency and tokens.
9. The header `X-Request-ID` is in each response and each log line.

### Non-functional requirements
- 10 parallel requests with a model time of 0.5 seconds take less than 2.5 seconds in total.
- Logs are JSON and contain no texts and no keys.
- Tests run without a real model. CI runs linter, types, tests and a container build.

## Suggested architecture
```mermaid
flowchart LR
  C[customer] --> A[auth + limit] --> K{cache?}
  K -->|hit| R[response]
  K -->|miss| B[circuit breaker] --> M[model client: deadline, retry, slots] --> S[schema check] --> R
  M -.-> P[(model provider or mock)]
  A & M & S --> O[logs, metrics, traces]
```

## Suggested technology stack
FastAPI, Pydantic, httpx, uvicorn, Redis (second version), OpenTelemetry or Prometheus client, pytest, Docker, GitHub Actions.

## Folder structure
```text
analysis-api/
├── src/analysis_api/
│   ├── main.py            # app and lifespan
│   ├── routes.py
│   ├── security.py        # keys and limits
│   ├── model_client.py    # deadline, retry, breaker
│   ├── cache.py
│   └── observability.py
├── tests/
├── load/
├── Dockerfile
├── docker-compose.yml
└── .github/workflows/ci.yml
```

## Implementation steps
1. Start the mock: `python validation/mock_model.py --port 9001`. Try the modes `ok`, `slow`, `down`, `limit` and `garbage` through `/admin`.
2. Build the simplest way: request, model call, schema, response.
3. Add request ids, error objects and structured logs before you add functions.
4. Add authentication and limits with tests that use a fake clock.
5. Write the model client with deadline, retry and limited parallel calls. Test each failure with a fake transport.
6. Add the circuit breaker and the cache. Think about what belongs in the cache key.
7. Add health endpoints and metrics.
8. Run the acceptance tests, then a load test, and find the limit.
9. Move cache and limits to Redis and run two instances.

## Input examples
```text
POST /v1/analyses
Authorization: Bearer test-key-1

{"text": "The delivery arrived two days late but the support team solved the problem quickly."}
```

## Expected outputs
```json
{"summary": "Late delivery, quick solution by support.", "sentiment": "neutral", "model": "small-model",
 "usage": {"prompt_tokens": 38, "completion_tokens": 13}, "cached": false, "request_id": "8f2c..."}
```
Error example with status 504:
```json
{"error": {"code": "model_timeout", "message": "The model did not answer in time."}, "request_id": "8f2c..."}
```

## Test cases
| Situation | Expected |
|---|---|
| Missing or wrong key | 401 |
| Empty text, text with 20,001 characters | 422, and 413 or 422 |
| Same text twice, same customer | One model call |
| Same text, other customer | Second model call |
| Model hangs | 503 or 504 within 10 seconds |
| Model returns invalid JSON | 502 or 503, never 200 |
| 90 requests in a burst | At least 15 responses with 429 |
| Model works again | Service recovers without a restart |

## Edge cases
- The customer ends the connection before the answer arrives
- The model sends `Retry-After`
- Two identical requests arrive at the same time
- Restart while requests are running

## Validation
```text
python validation/acceptance.py --api http://127.0.0.1:8000 --mock http://127.0.0.1:9001 --key test-key-1 --other-key test-key-2
```
All 20 checks must pass. Reference: `assessments/answer-keys/projects/13_production_api.py`.

## Evaluation rubric
| Criterion | Weight | Minimum | Full score (4) means |
|---|---|---|---|
| Contract and correctness | 30 | 3 | All acceptance checks pass |
| Resilience | 25 | 3 | Each failure mode tested, recovery shown |
| Observability | 20 | 2 | A problem can be explained from logs and metrics alone |
| Performance | 15 | 2 | Load test with limit and bottleneck |
| Delivery | 10 | 2 | CI, small container, documentation |

## Stretch goals
- Streaming endpoint that stops the model call if the customer leaves
- Second provider as fallback with its own evaluation
- Token limits per customer instead of request limits

## Interview discussion points
- How do you divide the 10 seconds between attempts?
- Why does the cache key contain the customer, although the text is the same?
- The provider is slow but not broken. What does your service do?
- What changes when you run three instances?

## Completion checklist
- [ ] All acceptance checks pass
- [ ] Unit tests with fake clock and fake transport
- [ ] Load test report with limit and bottleneck
- [ ] Dashboard or metrics page shows latency, errors, tokens and cache hits
- [ ] CI builds and tests the container
- [ ] No texts and no secrets in the logs
