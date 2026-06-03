# Single API Test Model

## Purpose

This project tests multiple APIs from the same service, but each API is tested independently.

The documentation model is:

```text
Shared service context
  -> API catalog
  -> Per-test-type execution reports
  -> Per-API summary reports
  -> Overall service recommendation
```

## Shared Context

The following information is shared by all API tests and should not be repeated in every API report:

| Shared Item | Source Document |
|---|---|
| End-to-end architecture | `strategy/02-architecture.md` |
| API catalog | `strategy/03-api-catalog.md` |
| Test scope | `strategy/04-test-scope.md` |
| Environment and infrastructure | `strategy/05-environment-and-infra.md` |
| Metrics and SLO | `strategy/07-metrics-and-slo.md` |
| Risks and assumptions | `strategy/08-risk-and-assumptions.md` |
| JMeter execution process | `runbooks/jmeter-performance-test-guide.zh-CN.md` |

## Per-API Testing

For each API, run the required test types independently.

Recommended minimum set:

| Test Type | Required | Purpose |
|---|---|---|
| Baseline | Yes | Establish low-load reference |
| Load | Yes | Validate target load |
| Capacity | Yes | Find maximum safe capacity |
| Spike | Recommended | Validate sudden traffic increase |
| Soak | Recommended for critical APIs | Detect long-term stability issues |
| Stress | Optional | Understand overload behavior |
| Breakpoint | Optional | Find hard limit |
| Recovery | Optional | Validate recovery behavior |
| Scalability | Optional | Compare infrastructure shapes |

## Report Placement

Use test-type `report.md` files as reusable templates:

```text
reports/load/report.md
reports/capacity/report.md
reports/spike/report.md
```

For each actual run, copy the relevant template to:

```text
reports/<test-type>/<api-id>/<run-id>.md
```

Use per-API reports to summarize one API across all executed test types:

```text
reports/by-api/<api-name>.md
```

## Recommended Run ID

Use a run ID that includes API name, test type, date, and sequence.

```text
<api-id>-<test-type>-<yyyy-mm-dd>-run-<nn>
```

Examples:

```text
get-user-by-id-load-2026-06-03-run-01
create-order-capacity-2026-06-03-run-01
search-items-spike-2026-06-03-run-01
```

## Evidence Placement

Recommended evidence path:

```text
evidence/jmeter-html/<api-id>/<test-type>/<run-id>/
evidence/grafana-screenshots/<api-id>/<test-type>/<run-id>/
evidence/logs/<api-id>/<test-type>/<run-id>/
evidence/traces/<api-id>/<test-type>/<run-id>/
```

Example:

```text
evidence/jmeter-html/create-order/capacity/create-order-capacity-2026-06-03-run-01/result.jtl
```
