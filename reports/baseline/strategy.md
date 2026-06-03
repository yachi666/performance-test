# Baseline Test Strategy

## Objective

Establish the reference behavior of the API under very low and stable load. Baseline results are used to compare later load, capacity, stress, spike, and soak tests.

## Recommended Load Profile

| Phase | Duration | Concurrent Users | Ramp-up | Target RPS | Purpose |
|---|---:|---:|---:|---:|---|
| Warm-up | 5 min | TODO | TODO | TODO | Warm cache and connections |
| Baseline hold | 15-30 min | TODO | TODO | TODO | Measure stable low-load behavior |
| Ramp-down | 2 min | 0 | 2 min | 0 | Clean shutdown |

## Success Criteria

- Error rate is near zero.
- Latency is stable with no obvious drift.
- Load generator is not saturated.
- Server-side metrics are comfortably below resource limits.

