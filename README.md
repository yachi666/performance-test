# API Performance Test Workspace

This repository contains the documentation, JMeter assets, raw evidence, analysis, and reports for API performance testing.

The current test model is:

- One service is tested.
- Multiple APIs from the same service are tested independently.
- All APIs share the same environment, infrastructure, metrics, and SLO definitions unless a report explicitly says otherwise.
- JMeter is the primary load generation tool.
- Test results are recorded both by test type and by API.

Chinese version: [README.zh-CN.md](README.zh-CN.md)

## Goals

This workspace is designed to make performance testing:

- Reproducible: another engineer can run the same test with the same inputs.
- Traceable: every conclusion links to JMeter output, metrics, logs, traces, or database evidence.
- Comparable: results can be compared across APIs, test types, releases, and infrastructure changes.
- Actionable: each finding leads to a clear recommendation, risk, or follow-up task.

## Directory Map

```text
strategy/        Shared strategy, architecture, API catalog, environment, workload model, SLO, and assumptions
test-plans/      JMeter .jmx files, environment properties, data files, and payloads
reports/         Test-type execution reports and overall summaries
reports/by-api/  Per-API summaries across all executed test types
analysis/        Bottleneck, error, database, dependency, cost, and tuning analysis
evidence/        Raw evidence such as JMeter HTML reports, .jtl files, screenshots, logs, traces, and DB snapshots
runbooks/        Step-by-step guides for execution, metric collection, and result interpretation
AGENTS.md        Instructions for future agents that update reports or analyze test artifacts
```

## Key Documents

| Document | Purpose |
|---|---|
| `strategy/00-overview.md` | High-level purpose, objectives, and outputs |
| `strategy/01-test-strategy.md` | Global performance test method and pass/fail model |
| `strategy/02-architecture.md` | End-to-end architecture and traffic flow |
| `strategy/03-api-catalog.md` | List of APIs tested independently |
| `strategy/04-test-scope.md` | In-scope and excluded APIs / journeys |
| `strategy/05-environment-and-infra.md` | Shared environment and infrastructure details |
| `strategy/06-workload-model.md` | Per-API load targets, payloads, and data model |
| `strategy/07-metrics-and-slo.md` | Metrics, thresholds, and success criteria |
| `strategy/09-single-api-test-model.md` | How to organize independent API tests |
| `runbooks/jmeter-performance-test-guide.zh-CN.md` | Chinese JMeter execution manual |
| `runbooks/jmeter-execution-manual.md` | English JMeter execution manual |
| `reports/by-api/_template.md` | Template for per-API summary reports |

## Recommended Workflow

1. Fill shared service context under `strategy/`.
2. Add all tested APIs to `strategy/03-api-catalog.md`.
3. Define per-API load targets in `strategy/06-workload-model.md`.
4. Prepare JMeter plans under `test-plans/jmeter/`.
5. Prepare environment properties under `test-plans/config/`.
6. Execute one API and one test type at a time.
7. Save JMeter output, metrics screenshots, logs, traces, and DB evidence under `evidence/`.
8. Copy `reports/<test-type>/report.md` to `reports/<test-type>/<api-id>/<run-id>.md` and fill the copied run report.
9. Update or create the relevant `reports/by-api/<api-id>.md`.
10. Update `reports/01-overall-results.md` and analysis documents when the result changes the broader conclusion.
11. Finalize `reports/00-executive-summary.md` when all required API tests are complete.

## Test Types

| Test Type | Purpose | Run Report Template |
|---|---|---|
| Baseline | Establish low-load reference behavior | `reports/baseline/report.md` |
| Load | Validate expected target load | `reports/load/report.md` |
| Capacity | Find maximum safe capacity within SLO | `reports/capacity/report.md` |
| Stress | Observe behavior beyond expected limits | `reports/stress/report.md` |
| Spike | Validate sudden traffic surge and recovery | `reports/spike/report.md` |
| Soak | Detect long-running stability issues | `reports/soak/report.md` |
| Breakpoint | Find hard failure or unacceptable degradation point | `reports/breakpoint/report.md` |
| Recovery | Verify recovery after overload or fault | `reports/recovery/report.md` |
| Scalability | Measure benefit from infrastructure scaling | `reports/scalability/report.md` |

## Report Model

There are two report views:

```text
reports/<test-type>/report.md
```

`report.md` is the template for one test-type execution. Do not backfill real results directly into this shared template when multiple APIs are tested.

For each actual run, copy it to:

```text
reports/<test-type>/<api-id>/<run-id>.md
```

Example:

```text
reports/capacity/create-order/create-order-capacity-2026-06-03-run-01.md
```

The copied run report must include the exact executed strategy: duration, concurrency, ramp-up, hold, target RPS, actual RPS, evidence, and conclusion.

```text
reports/by-api/<api-id>.md
```

Use this to summarize one API across all executed test types. Start from `reports/by-api/_template.md`.

## Evidence Naming

Recommended run ID:

```text
<api-id>-<test-type>-<yyyy-mm-dd>-run-<nn>
```

Example:

```text
create-order-capacity-2026-06-03-run-01
```

Recommended evidence layout:

```text
evidence/
  jmeter-html/<api-id>/<test-type>/<run-id>/
    result.jtl
    jmeter.log
    html-report/
  grafana-screenshots/<api-id>/<test-type>/<run-id>/
  logs/<api-id>/<test-type>/<run-id>/
  traces/<api-id>/<test-type>/<run-id>/
  db-snapshots/<api-id>/<test-type>/<run-id>/
```

## Minimum Inputs for Report Backfill

Provide as many of these as possible after each run:

- API ID, method, and path
- Test type and run date
- JMeter `.jmx`
- JMeter `.properties`
- JMeter `.jtl`
- JMeter HTML report
- JMeter command and execution log
- Grafana / APM screenshots or metric exports
- Application logs and traces for the test window
- Database metrics or slow query evidence
- Environment name and application version
- Manual observations during the run

## Report Completion Rule

Every report must be understandable without opening the JMeter plan first.

At minimum, each `report.md` should include:

- API under test
- Executed load profile: duration, concurrency, ramp-up, hold, ramp-down, target RPS, and actual RPS
- Test data and payload model
- Shared environment reference
- JMeter plan, properties, data files, and command used
- Success criteria and actual results
- Links to raw evidence
- Findings, conclusion, and follow-up actions

## Status Convention

| Status | Meaning |
|---|---|
| PASS | All success criteria are met and no material risk is observed |
| WARN | Main criteria are met but risks, anomalies, or follow-up actions remain |
| FAIL | One or more success criteria are not met |
