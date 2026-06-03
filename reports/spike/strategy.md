# Spike Test Strategy

## Objective

Validate how the API behaves when traffic increases sharply and then returns to normal. The test should measure spike tolerance, error behavior, autoscaling behavior, and recovery time.

## Recommended Load Profile

| Phase | Duration | Concurrent Users | Ramp-up | Target RPS | Purpose |
|---|---:|---:|---:|---:|---|
| Warm-up | 5-10 min | TODO | TODO | TODO | Establish normal behavior |
| Spike-up | 30 sec - 2 min | TODO -> TODO | TODO | TODO | Simulate sudden traffic increase |
| Spike hold | 5-15 min | TODO | N/A | TODO | Measure behavior during spike |
| Recovery | 10-15 min | TODO | TODO | TODO | Confirm return to baseline |

## Success Criteria

- Error rate stays below spike threshold.
- P95/P99 latency stays within spike threshold or degrades acceptably.
- No crash, restart, or unsafe saturation.
- System returns to baseline latency and error rate within the expected recovery window.

