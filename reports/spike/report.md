# Spike Test Report

## Test Metadata

| Item | Value |
|---|---|
| Run ID | TODO |
| API ID | TODO |
| Method | TODO |
| Path | TODO |
| Test date | TODO |
| Environment | TODO |
| Application version | TODO |
| JMeter plan | TODO |
| JMeter properties | TODO |
| Tester | TODO |
| Status | TODO |

## Executed Strategy

This section records the exact spike strategy used in this run.

| Phase | Duration | Concurrent Users | Ramp-up | Target RPS | Actual RPS | Notes |
|---|---:|---:|---:|---:|---:|---|
| Warm-up | TODO | TODO | TODO | TODO | TODO | TODO |
| Spike-up | TODO | TODO -> TODO | TODO | TODO | TODO | TODO |
| Spike hold | TODO | TODO | N/A | TODO | TODO | TODO |
| Recovery | TODO | TODO | TODO | TODO | TODO | TODO |

## Transaction / Sampler Results

| Transaction or Sampler | Target RPS During Spike | Actual Count | Error Rate | P95 | P99 | Notes |
|---|---:|---:|---:|---:|---:|---|
| TODO | TODO | TODO | TODO | TODO | TODO | TODO |

## Spike Results

| Metric | Normal Target | Spike Target | Actual During Spike | Actual After Recovery | Status |
|---|---:|---:|---:|---:|---|
| P95 latency | TODO | TODO | TODO | TODO | TODO |
| P99 latency | TODO | TODO | TODO | TODO | TODO |
| Error rate | TODO | TODO | TODO | TODO | TODO |
| Recovery time | TODO | TODO | TODO | TODO | TODO |
| Pod / process restarts | 0 | 0 | TODO | TODO | TODO |

## Recovery Analysis

| Signal | Before Spike | During Spike | Recovery Window | Returned to Baseline |
|---|---:|---:|---:|---|
| Throughput | TODO | TODO | TODO | TODO |
| P95 latency | TODO | TODO | TODO | TODO |
| Error rate | TODO | TODO | TODO | TODO |
| CPU | TODO | TODO | TODO | TODO |
| Memory | TODO | TODO | TODO | TODO |

## Request Payload and Data Model

| Item | Value |
|---|---|
| Payload source | TODO |
| Payload size profile | TODO |
| Data source | TODO |
| Data reuse policy | TODO |
| Cleanup requirement | TODO |

## Success Criteria

| Metric | Threshold | Actual | Status |
|---|---:|---:|---|
| Throughput | TODO | TODO | TODO |
| Average latency | TODO | TODO | TODO |
| P50 latency | TODO | TODO | TODO |
| P90 latency | TODO | TODO | TODO |
| P95 latency | TODO | TODO | TODO |
| P99 latency | TODO | TODO | TODO |
| Error rate | TODO | TODO | TODO |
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

- JMeter HTML report: TODO
- JMeter `.jtl`: TODO
- Grafana screenshots: TODO
- Logs: TODO
- Traces: TODO

## Findings and Conclusion

TODO

## Follow-Up Actions

| Action | Priority | Owner | Due Date | Status |
|---|---|---|---|---|
| TODO | TODO | TODO | TODO | TODO |

