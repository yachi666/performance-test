# Performance Test Strategy

## Scope

Current testing model:

- The current in-scope API is `api-adapter`.
- `api-adapter` forwards HTTP requests to a configured downstream API.
- For this assessment, the downstream API is replaced by a mock HTTP service on SHP.
- The target operating load is 100 TPS.
- The immediate sizing question is how many `api-adapter` pods are required to sustain 100 TPS.
- Each API will be tested independently if more APIs are added later.
- All APIs use the same shared environment and infrastructure unless explicitly stated in a report.
- Mixed business-flow or request-mix tests are out of scope unless added later.

## Out of Scope

- Real downstream business processing. The current scenario isolates `api-adapter` forwarding overhead by using a mock downstream service.
- Browser rendering performance
- Mobile client performance
- Third-party provider capacity beyond observed dependency latency
- Security penetration testing
- Functional correctness beyond validation required for performance scenarios

## Test Method

Performance testing will be executed with Apache JMeter. Tests should run from a controlled load generator environment and collect both client-side and server-side metrics.

Each run must record:

- JMeter plan version
- Git commit or application build version
- Environment name
- Infrastructure shape
- Load generator shape
- Test data version
- Start and end time
- Load profile
- Success criteria
- Raw JMeter results and observability evidence

## Test Progression

Recommended sequence:

1. Fix `api-adapter` to one pod and run baseline.
2. Run single-pod capacity to identify maximum safe TPS.
3. Compute recommended pod count for 100 TPS using safety margin.
4. Scale `api-adapter` to the recommended pod count and run load at 100 TPS.
5. Run a 30-minute soak at 100 TPS.
6. Optionally run scalability across one, two, and three pod shapes.
7. Optionally run stress, spike, breakpoint, and recovery tests if required by release risk.

This sequence reduces ambiguity. Baseline and capacity establish single-pod behavior before the 100 TPS sizing recommendation is validated.

## Pass and Fail Model

A test should be marked `PASS`, `WARN`, or `FAIL`.

| Status | Meaning |
|---|---|
| PASS | All success criteria are met and no material risk is observed |
| WARN | Main criteria are met but there are risks, anomalies, or follow-up actions |
| FAIL | One or more success criteria are not met |

## Evidence Requirements

Each report should link to evidence stored under `evidence/` or the test-specific report directory.

Required evidence:

- JMeter `.jtl` raw result
- JMeter HTML report
- JMeter command or execution log
- Application metrics screenshots or exports
- Error logs for the test window
- Infrastructure metrics for the test window
