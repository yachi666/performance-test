# Metrics and SLO

## Success Criteria

Adjust these thresholds to match your real business SLO.

| Metric | Target | Notes |
|---|---:|---|
| Target operating throughput | 100 TPS | Applies to `api-adapter` load validation and 30-minute soak |
| Capacity discovery ladder | 20 / 40 / 60 / 80 / 100 TPS | Initial one-pod staging/prod-like capacity profile |
| Error rate | < 1% | Exclude expected business validation errors only if documented |
| P95 latency under normal load | <= 200 ms | Initial test acceptance threshold for mock-downstream forwarding; measured by JMeter and compared with APM |
| P99 latency under normal load | <= 500 ms | Initial test acceptance threshold; recalibrate after baseline if needed |
| P95 latency during spike | <= 500 ms | Initial spike threshold; only applies when spike testing is executed |
| Recovery time after spike | <= 5 min | Initial recovery threshold; only applies when spike or recovery testing is executed |
| Soak duration | 30 min | Stability confirmation for the selected pod count at 100 TPS |
| CPU utilization | < 75% sustained | Component-specific |
| Memory utilization | No unbounded growth | Especially for soak |
| DB connection pool saturation | 0 sustained saturation | Component-specific |
| Pod / process restarts | 0 | Unless intentionally tested |

## Client-Side Metrics

- Throughput / RPS
- Average latency
- Median / P90 / P95 / P99 latency
- Min / max latency
- Error rate
- Timeout count
- HTTP status distribution
- Assertion failure count

## Server-Side Metrics

- CPU, memory, network, disk IO
- GC count and pause time
- Thread pool usage
- Connection pool usage
- Queue depth and consumer lag
- Database latency and slow queries
- Cache hit rate and latency
- External dependency latency and error rate

## Interpretation Notes

JMeter latency should be compared with server-side latency. A large gap may indicate network delay, TLS overhead, load generator saturation, or client-side bottlenecks.

The latency thresholds above are initial performance-test acceptance thresholds for the current `api-adapter` mock-downstream scenario. They should not be treated as final business SLA until product and service owners confirm user-facing requirements. After baseline, if the measured P95/P99 distribution is much lower or higher than these thresholds, record the evidence and recalibrate before final PASS/FAIL decisions.
