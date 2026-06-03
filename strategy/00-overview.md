# Performance Test Overview

## Purpose

This document set defines how to plan, execute, analyze, and report API performance tests using JMeter.

The goal is to produce test results that are:

- Reproducible: another engineer can run the same scenario with the same inputs.
- Traceable: every conclusion links back to JMeter output, metrics, logs, or traces.
- Comparable: repeated runs can be compared across versions, environments, and infrastructure changes.
- Actionable: each finding leads to a clear decision, risk, or tuning recommendation.

## Test Objectives

- Validate whether `api-adapter` can sustain the target operating load of 100 TPS.
- Identify the maximum safe capacity of a single `api-adapter` pod before SLO degradation.
- Recommend the number of `api-adapter` pods required to run at 100 TPS with safety margin.
- Validate the recommended pod count with a 100 TPS load test.
- Run a 30-minute soak test at 100 TPS to check short-term stability, latency drift, error drift, memory growth, and restarts.
- Preserve JMeter, Grafana/APM, log, trace, and infrastructure evidence for each run.

## Primary Outputs

- Global strategy and execution methodology
- API catalog and per-API result summaries
- JMeter test plans and configuration
- Per-test-type strategy and report
- Raw evidence and observability snapshots
- Bottleneck analysis and tuning recommendations
- Final executive summary and capacity recommendation

## Test Types

| Test Type | Purpose | Report |
|---|---|---|
| Baseline | Establish low-load reference behavior | `reports/baseline/report.md` |
| Load | Validate expected production-like load | `reports/load/report.md` |
| Capacity | Find maximum safe capacity within SLO | `reports/capacity/report.md` |
| Stress | Observe behavior beyond expected limits | `reports/stress/report.md` |
| Spike | Validate sudden traffic surge and recovery | `reports/spike/report.md` |
| Soak | Detect long-duration stability issues | `reports/soak/report.md` |
| Breakpoint | Find hard failure or unacceptable degradation point | `reports/breakpoint/report.md` |
| Recovery | Verify recovery after overload or dependency failure | `reports/recovery/report.md` |
| Scalability | Measure performance gain after scaling resources | `reports/scalability/report.md` |

## Open Inputs Needed

- API endpoint method and path.
- API base URL for each environment.
- Expected response status and optional response-body assertion.
- Application version, image tag, or Git commit.
- Concrete latency SLO targets, especially normal-load P95/P99.
- Environment and infrastructure topology, including pod CPU/memory and SHP namespace/cluster.
- Observability tools and metric sources.
- Real request payload, if `{}` is not representative.
- Test execution window and tester.
