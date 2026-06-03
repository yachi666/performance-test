# API Performance Summary: api-adapter

## API Metadata

| Item | Value |
|---|---|
| API ID | api-adapter |
| Method | TODO |
| Path | TODO |
| Priority | P0 |
| Auth required | No |
| Payload type | HTTP request body; current placeholder is `{}` |
| Data dependency | Mock downstream HTTP service |
| Shared environment | `strategy/05-environment-and-infra.md` |
| Shared SLO | `strategy/07-metrics-and-slo.md` |

## Test Coverage

| Test Type | Required | Status | Latest Run | Latest Run Report | Evidence |
|---|---|---|---|---|---|
| Baseline | Yes | Prepared | api-adapter-baseline-2026-06-03-run-01 | `reports/baseline/api-adapter/api-adapter-baseline-2026-06-03-run-01.md` | `evidence/jmeter-html/api-adapter/baseline/api-adapter-baseline-2026-06-03-run-01/` |
| Load | Yes | Prepared | api-adapter-load-2026-06-03-run-01 | `reports/load/api-adapter/api-adapter-load-2026-06-03-run-01.md` | `evidence/jmeter-html/api-adapter/load/api-adapter-load-2026-06-03-run-01/` |
| Capacity | Yes | Prepared | api-adapter-capacity-2026-06-03-run-01 | `reports/capacity/api-adapter/api-adapter-capacity-2026-06-03-run-01.md` | `evidence/jmeter-html/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/` |
| Spike | Recommended | TODO | TODO | `reports/spike/api-adapter/<run-id>.md` | TODO |
| Soak | Recommended | Prepared | api-adapter-soak-2026-06-03-run-01 | `reports/soak/api-adapter/api-adapter-soak-2026-06-03-run-01.md` | `evidence/jmeter-html/api-adapter/soak/api-adapter-soak-2026-06-03-run-01/` |
| Stress | Optional | TODO | TODO | `reports/stress/api-adapter/<run-id>.md` | TODO |
| Breakpoint | Optional | TODO | TODO | `reports/breakpoint/api-adapter/<run-id>.md` | TODO |
| Recovery | Optional | TODO | TODO | `reports/recovery/api-adapter/<run-id>.md` | TODO |
| Scalability | Optional | TODO | TODO | `reports/scalability/api-adapter/<run-id>.md` | TODO |

## Latest Result Summary

| Test Type | Target Load | Peak Throughput | P95 | P99 | Error Rate | Status |
|---|---:|---:|---:|---:|---:|---|
| Baseline | 10 TPS default staging profile | TODO | TODO | TODO | TODO | TODO |
| Load | 100 TPS | TODO | TODO | TODO | TODO | TODO |
| Capacity | 20 / 40 / 60 / 80 / 100 TPS staging ladder | TODO | TODO | TODO | TODO | TODO |
| Spike | TODO | TODO | TODO | TODO | TODO | TODO |
| Soak | 100 TPS for 30 minutes after ramp-up | TODO | TODO | TODO | TODO | TODO |

## Capacity Recommendation

| Item | Value | Evidence |
|---|---:|---|
| Single-pod maximum safe capacity | TODO | TODO |
| Single-pod recommended operating limit | TODO | TODO |
| Recommended pod count for 100 TPS | TODO | TODO |
| Safety margin | 25% reserved in sizing formula | `runbooks/api-adapter-100tps-pod-sizing.zh-CN.md` |
| First bottleneck | TODO | TODO |

## Findings

TODO: Fill after baseline, single-pod capacity, 100 TPS load, and 30-minute soak are executed.

## Open Issues

| Issue | Severity | Owner | Evidence | Next Step |
|---|---|---|---|---|
| API method/path/base URL are not confirmed | High | TODO | `test-plans/config/staging.properties` | Fill endpoint properties before execution |
| Latency SLO thresholds are not confirmed | High | TODO | `strategy/07-metrics-and-slo.md` | Define P95/P99 targets before PASS/FAIL decision |
| Representative request payload is not confirmed | Medium | TODO | `test-plans/data/api-adapter/payload.json` | Replace `{}` if real payload is different |
| Single-pod capacity is unknown | High | TODO | `reports/capacity/api-adapter/api-adapter-capacity-2026-06-03-run-01.md` | Run one-pod capacity test |

## Conclusion

TODO: No capacity recommendation is available until the one-pod capacity test, 100 TPS load test, and 30-minute soak test are complete.
