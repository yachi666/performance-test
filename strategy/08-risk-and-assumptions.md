# Risks and Assumptions

## Assumptions

| Assumption | Owner | Validation Method |
|---|---|---|
| `api-adapter` does not require authentication for this performance scenario | Test owner | Verify JMeter request headers and API response behavior during baseline |
| Downstream mock service returns immediately and does not intentionally throttle | Platform / service owner | Monitor mock downstream latency, error rate, CPU, memory, and restarts |
| Current sizing goal is 100 TPS for `api-adapter` | Test owner / product owner | Confirm before final recommendation |
| 30-minute soak is sufficient for this sizing exercise, but not a full long-duration production-readiness soak | Test owner | Document soak duration and residual risk in the run report |

## Risks

| Risk | Impact | Mitigation | Owner |
|---|---|---|---|
| Test environment differs from production | Results may not predict production capacity | Document differences and apply conservative margin | TODO |
| Test data is unrealistic | Latency and cache behavior may be misleading | Replace placeholder `{}` with production-like payload distribution when available | TODO |
| Load generator saturates | Results may reflect client bottleneck | Monitor generator CPU, memory, network, and JMeter errors | TODO |
| External dependencies throttle traffic | API capacity may be hidden by dependency limits | Monitor mock downstream metrics and document that real downstream processing is out of scope | TODO |
| Cache warm-up changes results | Cold and warm behavior may differ | Record cache state before each run | TODO |
| Single-pod capacity is unknown | 100 TPS pod count may be over- or under-estimated | Run one-pod capacity first, then validate the recommended pod count with 100 TPS load and 30-minute soak | TODO |
