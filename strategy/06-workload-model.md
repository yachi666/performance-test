# Workload Model

## Production Traffic Assumptions

| Metric | Value | Source |
|---|---:|---|
| Average RPS | TODO | Production traffic source pending |
| Peak RPS | TODO | TODO |
| Daily request volume | TODO | TODO |
| Peak concurrent users | TODO | TODO |
| Average payload size | TODO | Representative payload pending |
| Peak payload size | TODO | Representative payload pending |

## Per-API Load Model

Because each API is tested independently, define load targets per API instead of using a mixed request distribution.

| API ID | Method | Path | Normal RPS | Peak RPS | Target Concurrency | Payload Profile | Notes |
|---|---|---|---:|---:|---:|---|---|
| api-adapter | TODO | TODO | 100 | TODO | 100 | Current placeholder `{}` from `test-plans/data/api-adapter/payload.json`; real payload pending | No auth; forwards to mock downstream HTTP service |

## Request Mix

Use this section only if mixed traffic testing is added later.

| API / Transaction | Weight | Target RPS at Normal Load | Target RPS at Peak Load | Notes |
|---|---:|---:|---:|---|
| N/A | N/A | N/A | N/A | Each API is currently tested independently |

## User Behavior Model

| Behavior | Value |
|---|---|
| Think time | Not modeled; target TPS is controlled by JMeter Constant Throughput Timer |
| Session duration | N/A for single API independent test |
| Login frequency | N/A; API does not require authentication |
| Token refresh behavior | N/A; API does not require authentication |
| Data reuse allowed | Yes for current mock downstream scenario |
| Cache warm-up required | TODO; confirm whether `api-adapter` or platform caches affect forwarding path |

## Test Data Model

| Data Type | Source | Volume | Reuse Policy | Cleanup |
|---|---|---:|---|---|
| Users | N/A | 0 | N/A | N/A |
| Payloads | `test-plans/data/api-adapter/payload.json` referenced by `test-plans/data/api-adapter/api-adapter-data.csv` | 1 placeholder payload; real distribution pending | Reuse allowed for mock downstream scenario | No cleanup expected |
| Reference data | TODO | TODO | TODO | TODO |

## Data Quality Risks

- Current `{}` payload may underrepresent real request parsing, serialization, validation, and forwarding cost.
- Repeated payloads can hide data-dependent latency or cache behavior.
- Mock downstream isolates forwarding overhead but does not represent full real downstream processing.
- If `api-adapter` has caches or connection warm-up behavior, baseline and capacity should record warm/cold state.
