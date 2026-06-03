# Capacity Test Report

## Test Metadata

| Item | Value |
|---|---|
| Run ID | api-adapter-capacity-2026-06-03-run-01 |
| API ID | api-adapter |
| Method | TODO |
| Path | TODO |
| Test date | 2026-06-03 |
| Environment | staging |
| Application version | v0.0.1 |
| JMeter plan | `test-plans/jmeter/api-adapter-capacity-test.jmx` |
| JMeter properties | `test-plans/config/staging.properties` |
| Tester | TODO |
| Status | TODO |

## Executed Strategy

| Step | Duration | Concurrent Users | Ramp-up | Target RPS | Actual RPS | Result | Notes |
|---|---:|---:|---:|---:|---:|---|---|
| Step 1 | 600 sec hold after 180 sec ramp-up | 20 | 180 sec | 20 | TODO | TODO | Single-pod discovery ladder |
| Step 2 | 600 sec hold after 60 sec ramp-up | 40 | 60 sec | 40 | TODO | TODO | Single-pod discovery ladder |
| Step 3 | 600 sec hold after 60 sec ramp-up | 60 | 60 sec | 60 | TODO | TODO | Single-pod discovery ladder |
| Step 4 | 600 sec hold after 60 sec ramp-up | 80 | 60 sec | 80 | TODO | TODO | Single-pod discovery ladder |
| Step 5 | 600 sec hold after 60 sec ramp-up | 100 | 60 sec | 100 | TODO | TODO | Single-pod discovery ladder |

## Capacity Finding

| Item | Value | Evidence |
|---|---:|---|
| Maximum safe capacity | TODO | TODO |
| First failing point | TODO | TODO |
| Recommended operating limit | TODO | TODO |
| Recommended safety margin | TODO | TODO |

## Results by Step

| Step | Throughput | P95 | P99 | Error Rate | CPU | Memory | DB Pool | Status |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO | TODO |

## Bottleneck Analysis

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
| Throughput | Step target TPS: 20 / 40 / 60 / 80 / 100 | TODO | TODO |
| Average latency | TODO | TODO | TODO |
| P50 latency | TODO | TODO | TODO |
| P90 latency | TODO | TODO | TODO |
| P95 latency | <= 200 ms under accepted normal-load step | TODO | TODO |
| P99 latency | <= 500 ms under accepted normal-load step | TODO | TODO |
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

- JMeter HTML report: `evidence/jmeter-html/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/html-report/`
- JMeter `.jtl`: `evidence/jmeter-html/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/result.jtl`
- JMeter log: `evidence/jmeter-html/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/jmeter.log`
- Grafana screenshots: `evidence/grafana-screenshots/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/`
- Logs: `evidence/logs/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/`
- Traces: `evidence/traces/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/`

## Findings and Conclusion

TODO

## Follow-Up Actions

| Action | Priority | Owner | Due Date | Status |
|---|---|---|---|---|
| TODO | TODO | TODO | TODO | TODO |
