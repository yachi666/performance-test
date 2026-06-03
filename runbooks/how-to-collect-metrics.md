# How to Collect Metrics

## Required Time Window

For every run, record:

- Test start time
- Test end time
- Warm-up window
- Main load window
- Recovery window, if applicable

Use the same time window across JMeter, Grafana, APM, logs, and traces.

## Minimum Dashboard Captures

Capture these charts:

- API throughput
- API latency P50/P95/P99
- API error rate
- CPU and memory
- GC and thread pool metrics, if applicable
- Database CPU, latency, connection pool, slow queries
- Cache latency, hit rate, evictions
- Queue depth and consumer lag
- External dependency latency and error rate
- Pod or process restart count

## Pod Sizing Metrics for 100 TPS

When evaluating how many `api-adapter` pods are needed for 100 TPS, capture the same charts for each pod-count scenario.

Required scenario metadata:

| Item | Value |
|---|---|
| API ID | `api-adapter` |
| Target TPS | 100 |
| Pod count | TODO |
| CPU / memory per pod | TODO |
| Application version | TODO |
| Mock downstream shape | TODO |
| Test type | baseline / capacity / load / soak / scalability |
| Run ID | TODO |

For each run, capture:

- Per-pod request rate.
- Per-pod CPU and memory.
- Per-pod restart count.
- Total API TPS.
- API P50/P95/P99.
- API error rate.
- Mock downstream TPS, latency, error rate, CPU, and memory.
- JMeter host CPU, memory, network, generated TPS, and active threads.

For capacity runs, align screenshots with each load step so the highest passing step and first failing step are traceable.

For the 30-minute soak run, capture the full 30-minute window plus ramp-up. Trends matter more than a single screenshot.

## Evidence Naming

```text
evidence/grafana-screenshots/<api-id>/<test-type>/<run-id>/
evidence/cloud-metrics/<api-id>/<test-type>/<run-id>/
evidence/logs/<api-id>/<test-type>/<run-id>/
evidence/traces/<api-id>/<test-type>/<run-id>/
```
