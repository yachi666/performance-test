# Test Scope

## In-Scope APIs

| API | Method | Path | Scenario | Weight | Notes |
|---|---|---|---|---:|---|
| api-adapter | TODO | TODO | Single API forwarding performance test at 100 TPS target | 100% | No auth; forwards to mock downstream HTTP service |

## In-Scope User Journeys

| Journey | Steps | Business Priority | Included In Tests |
|---|---|---|---|
| Single API forwarding | JMeter sends HTTP request to `api-adapter`; `api-adapter` forwards to mock downstream; response is returned to JMeter | P0 | Yes |

## Excluded APIs

| API | Reason Excluded | Risk |
|---|---|---|
| Real downstream API | Replaced by mock HTTP service in this scenario | Results isolate forwarding overhead but do not represent full downstream business processing |

## Functional Validation During Performance Tests

Current baseline validation should confirm:

- `api-adapter` returns the expected HTTP status code.
- The mock downstream service receives forwarded requests.
- The mock downstream service returns immediately.
- No authentication header is required.
- JMeter sends the configured request body from `test-plans/data/api-adapter/payload.json`.
- JMeter sends `X-Correlation-ID` for traceability.
- JMeter assertions distinguish transport errors, HTTP errors, and assertion failures.

TODO: Add exact expected status codes and response body checks after the API contract is confirmed.
