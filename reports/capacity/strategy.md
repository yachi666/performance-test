# Capacity Test Strategy

## Objective

Find the maximum safe capacity where the API still satisfies agreed latency, error-rate, and stability criteria.

## Recommended Load Profile

Increase load in steps. Hold each step long enough for metrics to stabilize before moving to the next step.

| Step | Duration | Concurrent Users | Ramp-up | Target RPS | Exit Rule |
|---|---:|---:|---:|---:|---|
| Step 1 | 10-15 min | TODO | TODO | TODO | Continue if SLO passes |
| Step 2 | 10-15 min | TODO | TODO | TODO | Continue if SLO passes |
| Step 3 | 10-15 min | TODO | TODO | TODO | Continue if SLO passes |
| Step N | 10-15 min | TODO | TODO | TODO | Stop when SLO fails or saturation appears |

## Success Criteria

- Identify the highest passing load step.
- Identify the first failing load step.
- Document the primary bottleneck at or near failure.

