# Agent Guide

This file helps future agents quickly understand this project and safely update performance test reports.

## Project Summary

This is a JMeter-based API performance testing documentation workspace.

Current model:

- One service is tested.
- Multiple APIs from the same service are tested independently.
- All APIs share the same test environment and infrastructure unless a report explicitly says otherwise.
- Reports are maintained by test type and by API.
- Raw evidence should be preserved and linked from reports.

## Start Here

Read these files first:

1. `README.md`
2. `strategy/03-api-catalog.md`
3. `strategy/05-environment-and-infra.md`
4. `strategy/06-workload-model.md`
5. `strategy/07-metrics-and-slo.md`
6. `strategy/09-single-api-test-model.md`
7. `runbooks/jmeter-performance-test-guide.zh-CN.md`

If the user provides JMeter artifacts, also inspect:

- `.jmx` test plan
- `.properties` file
- `.jtl` raw result
- JMeter HTML report
- `jmeter.log`
- Grafana/APM screenshots or metric exports
- Logs, traces, database snapshots, or slow query evidence

## Documentation Responsibilities

When backfilling a test result, update the smallest correct set of documents:

| Situation | Update |
|---|---|
| One API test result is provided | Copy `reports/<test-type>/report.md` to `reports/<test-type>/<api-id>/<run-id>.md`, then update that run report and `reports/by-api/<api-id>.md` |
| Result changes overall service view | `reports/01-overall-results.md` |
| Result changes release/capacity recommendation | `reports/00-executive-summary.md` |
| Bottleneck is identified | `analysis/bottlenecks.md` |
| Errors or timeouts are material | `analysis/error-analysis.md` |
| DB is involved | `analysis/database-analysis.md` |
| External dependency is involved | `analysis/dependency-analysis.md` |
| Cost or infrastructure sizing is discussed | `analysis/cost-analysis.md` |
| Tuning actions are proposed | `analysis/tuning-recommendations.md` |

## Shared Information Rule

Do not duplicate shared environment information in every report.

Reference these shared documents instead:

- Environment and infrastructure: `strategy/05-environment-and-infra.md`
- Metrics and SLO: `strategy/07-metrics-and-slo.md`
- Workload model: `strategy/06-workload-model.md`
- API catalog: `strategy/03-api-catalog.md`

Only repeat environment details inside a report if the specific run differs from the shared environment.

## Report Backfill Workflow

1. Identify API ID, method, path, test type, environment, application version, and run date.
2. Confirm the run ID using this format:

   ```text
   <api-id>-<test-type>-<yyyy-mm-dd>-run-<nn>
   ```

3. Place or reference evidence under:

   ```text
   evidence/jmeter-html/<api-id>/<test-type>/<run-id>/
   evidence/grafana-screenshots/<api-id>/<test-type>/<run-id>/
   evidence/logs/<api-id>/<test-type>/<run-id>/
   evidence/traces/<api-id>/<test-type>/<run-id>/
   evidence/db-snapshots/<api-id>/<test-type>/<run-id>/
   ```

4. Copy `reports/<test-type>/report.md` to `reports/<test-type>/<api-id>/<run-id>.md`.
5. Fill the copied run report. Keep `reports/<test-type>/report.md` as the reusable template.
6. Create or update `reports/by-api/<api-id>.md` using `reports/by-api/_template.md`.
7. Update summary and analysis files only when the result changes the broader conclusion.

## Required Fields in Test-Type Reports

Every copied run report at `reports/<test-type>/<api-id>/<run-id>.md` must include:

- API ID, method, and path
- Test metadata: date, environment, application version, JMeter plan, properties, tester, status
- Executed strategy: duration, concurrency, ramp-up, hold, ramp-down, target RPS, actual RPS
- Request payload and data model
- Success criteria
- Result metrics: throughput, average latency, P50/P90/P95/P99, error rate, timeout count
- Server-side observations when available
- Evidence links
- Findings and conclusion
- Follow-up actions

## Required Fields in Per-API Reports

Every `reports/by-api/<api-id>.md` should summarize:

- API metadata
- Test coverage
- Latest result by test type
- Maximum safe capacity
- Recommended operating limit
- First observed bottleneck
- Open issues
- Final conclusion for this API

## JMeter Artifact Interpretation Notes

When reading `.jtl` files:

- Prefer percentiles over average latency.
- Separate assertion failures from transport or HTTP errors.
- Check whether failed samples are concentrated in a specific phase.
- Compare actual throughput against target throughput.
- Check whether JMeter itself was saturated before attributing bottlenecks to the API.

When reading JMeter HTML reports:

- Use the dashboard for overview.
- Use statistics tables for per-transaction latency and error rate.
- Use response code distribution to classify errors.
- Use time-series charts to identify phase-specific degradation.

## Status Convention

Use:

- `PASS`: all success criteria are met and no material risk is observed.
- `WARN`: main criteria are met but risks, anomalies, or follow-up actions remain.
- `FAIL`: one or more success criteria are not met.

Do not mark a report `PASS` if evidence is incomplete and the missing evidence affects the conclusion. Use `WARN` or leave status as `TODO`.

## Writing Style

- Keep `README.md` English-first.
- Use `README.zh-CN.md` for Chinese readers.
- Keep test reports factual and evidence-backed.
- Mark unknown values as `TODO`; do not invent missing metrics.
- When making an inference, explicitly say it is an inference.
- Keep raw data paths and report links precise.

## Safety and Editing Rules

- Do not delete raw evidence.
- Do not overwrite user-provided JMeter outputs.
- Do not change shared strategy or SLO thresholds unless the user asks for that change.
- Do not merge results from different APIs into one API report.
- Do not compare runs unless environment, application version, and load model differences are documented.
