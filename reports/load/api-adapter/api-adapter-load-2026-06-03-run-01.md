# Load Test Report

## Test Metadata

| Item | Value |
|---|---|
| Run ID | api-adapter-load-2026-06-03-run-01 |
| API ID | api-adapter |
| Method | TODO |
| Path | TODO |
| Test date | 2026-06-03 |
| Environment | staging |
| Application version | v0.0.1 |
| JMeter plan | `test-plans/jmeter/api-adapter-load-test.jmx` |
| JMeter properties | `test-plans/config/staging.properties` |
| Tester | TODO |
| Status | TODO |

## Executed Strategy

| Phase | Duration | Concurrent Users | Ramp-up | Target RPS | Actual RPS | Notes |
|---|---:|---:|---:|---:|---:|---|
| Target load | 1800 sec hold after 300 sec ramp-up | 100 | 300 sec | 100 | TODO | Validate target 100 TPS after recommended pod count is selected |
| Ramp-down | TODO | TODO | TODO | TODO | TODO | TODO |

## Transaction / Sampler Results

| Transaction or Sampler | Count | Error Rate | P95 | P99 | Notes |
|---|---:|---:|---:|---:|---|
| TODO | TODO | TODO | TODO | TODO | TODO |

## Results

| Metric | Target | Actual | Status |
|---|---:|---:|---|
| P95 latency | <= 200 ms | TODO | TODO |
| P99 latency | <= 500 ms | TODO | TODO |
| Error rate | TODO | TODO | TODO |
| Throughput | TODO | TODO | TODO |
| CPU sustained utilization | TODO | TODO | TODO |
| Memory growth | TODO | TODO | TODO |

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
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|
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

- JMeter HTML report: `evidence/jmeter-html/api-adapter/load/api-adapter-load-2026-06-03-run-01/html-report/`
- JMeter `.jtl`: `evidence/jmeter-html/api-adapter/load/api-adapter-load-2026-06-03-run-01/result.jtl`
- JMeter log: `evidence/jmeter-html/api-adapter/load/api-adapter-load-2026-06-03-run-01/jmeter.log`
- Grafana screenshots: `evidence/grafana-screenshots/api-adapter/load/api-adapter-load-2026-06-03-run-01/`
- Logs: `evidence/logs/api-adapter/load/api-adapter-load-2026-06-03-run-01/`
- Traces: `evidence/traces/api-adapter/load/api-adapter-load-2026-06-03-run-01/`

## Findings and Conclusion

TODO

## Follow-Up Actions

| Action | Priority | Owner | Due Date | Status |
|---|---|---|---|---|
| TODO | TODO | TODO | TODO | TODO |
