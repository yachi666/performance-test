# API Catalog

This document lists all APIs in the service that will be tested independently.

The environment, infrastructure, observability, and shared SLO definitions are maintained once in:

- `strategy/05-environment-and-infra.md`
- `strategy/07-metrics-and-slo.md`

Each API should have its own summary report under:

```text
reports/by-api/<api-name>.md
```

## API List

| API ID | Method | Path | Priority | Auth Required | Payload Type | Data Dependency | Included |
|---|---|---|---|---|---|---|---|
| api-adapter | TODO | TODO | P0 | No | HTTP request body; current placeholder is `{}` | Mock downstream HTTP service | Yes |

## Current Target API

`api-adapter` is the current performance test target. It accepts HTTP requests and forwards them to a configured downstream API.

For the current pressure test scenario, the downstream API is configured as a mock HTTP service deployed on SHP. The mock service exposes one empty HTTP endpoint and returns immediately after receiving a request.

Current confirmed facts:

- Authentication is not required.
- Target operating load is 100 TPS.
- Soak validation duration is 30 minutes.
- Method, path, base URL, expected response code, and representative request payload are still pending.

## API Naming Rule

Use stable file-safe names for API IDs.

Examples:

| API | Recommended API ID | Report File |
|---|---|---|
| `GET /users/{id}` | `get-user-by-id` | `reports/by-api/get-user-by-id.md` |
| `POST /orders` | `create-order` | `reports/by-api/create-order.md` |
| `GET /items/search` | `search-items` | `reports/by-api/search-items.md` |

## Shared Assumptions

- Each API is tested independently.
- All APIs use the same test environment unless a report explicitly says otherwise.
- Mixed business-flow testing is out of scope unless added later.
- Cross-API comparison should use the same environment, application version, JMeter version, and metric thresholds.
