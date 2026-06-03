# Soak Test Report

## Test Metadata

| Item | Value |
|---|---|
| Run ID | api-adapter-soak-2026-06-03-run-01 |
| API ID | api-adapter |
| Method | TODO |
| Path | TODO |
| Test date | 2026-06-03 |
| Environment | staging |
| Application version | v0.0.1 |
| JMeter plan | `test-plans/jmeter/api-adapter-soak-test.jmx` |
| JMeter properties | `test-plans/config/staging.properties` |
| Tester | TODO |
| Status | TODO |

## Executed Strategy

| Phase | Duration | Concurrent Users | Ramp-up | Target RPS | Actual RPS | Notes |
|---|---:|---:|---:|---:|---:|---|
| Soak | 1800 sec hold after 600 sec ramp-up | 100 | 600 sec | 100 | TODO | 30-minute stability confirmation at 100 TPS |
| Ramp-down | TODO | TODO | TODO | TODO | TODO | TODO |

## Stability Results

| Metric | Start | Middle | End | Trend | Status |
|---|---:|---:|---:|---|---|
| P95 latency | TODO | TODO | TODO | TODO | TODO |
| Error rate | TODO | TODO | TODO | TODO | TODO |
| Memory | TODO | TODO | TODO | TODO | TODO |
| CPU | TODO | TODO | TODO | TODO | TODO |
| DB connections | TODO | TODO | TODO | TODO | TODO |
| Queue depth | TODO | TODO | TODO | TODO | TODO |
| GC pause | TODO | TODO | TODO | TODO | TODO |

## Leak and Drift Analysis

TODO

## Request Payload and Data Model

| Item | Value |
|---|---|
| Payload source | `test-plans/data/api-adapter/payload.json` |
| Payload size profile | Placeholder `{}`; real payload pending |
| Data source | `test-plans/data/api-adapter/api-adapter-data.csv` |
| Data reuse policy | Reuse allowed for current mock downstream scenario |
| Cleanup requirement | None expected for current mock downstream scenario |

## Success Criteria

| Metric | Threshold | Actual | Status |
|---|---:|---:|---|
| Throughput | 100 TPS | TODO | TODO |
| Average latency | TODO | TODO | TODO |
| P50 latency | TODO | TODO | TODO |
| P90 latency | TODO | TODO | TODO |
| P95 latency | <= 200 ms | TODO | TODO |
| P99 latency | <= 500 ms | TODO | TODO |
| Error rate | < 1% | TODO | TODO |
| Timeout count | TODO | TODO | TODO |
| Assertion failures | TODO | TODO | TODO |

## Latency and Error Breakdown

| Transaction or Sampler | Count | Avg | P50 | P90 | P95 | P99 | Error Rate | Timeout Count | HTTP 4xx | HTTP 5xx |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |

## Server-Side Observations

| Component | Metric or Signal | Observation | Evidence |
|---|---|---|---|
| API service | TODO | TODO | TODO |
| Database | TODO | TODO | TODO |
| Cache | TODO | TODO | TODO |
| Queue / worker | TODO | TODO | TODO |
| External dependency | TODO | TODO | TODO |
| Load generator | TODO | TODO | TODO |

## Evidence

- JMeter HTML report: `evidence/jmeter-html/api-adapter/soak/api-adapter-soak-2026-06-03-run-01/html-report/`
- JMeter `.jtl`: `evidence/jmeter-html/api-adapter/soak/api-adapter-soak-2026-06-03-run-01/result.jtl`
- JMeter log: `evidence/jmeter-html/api-adapter/soak/api-adapter-soak-2026-06-03-run-01/jmeter.log`
- Grafana screenshots: `evidence/grafana-screenshots/api-adapter/soak/api-adapter-soak-2026-06-03-run-01/`
- Logs: `evidence/logs/api-adapter/soak/api-adapter-soak-2026-06-03-run-01/`
- Traces: `evidence/traces/api-adapter/soak/api-adapter-soak-2026-06-03-run-01/`

## Findings and Conclusion

TODO

## Follow-Up Actions

| Action | Priority | Owner | Due Date | Status |
|---|---|---|---|---|
| TODO | TODO | TODO | TODO | TODO |
