# JMeter Performance Test Execution Manual

## Purpose

This runbook explains how to prepare, execute, collect evidence, and report API performance tests using JMeter.

Use this document for all test types:

- Baseline
- Load
- Capacity
- Stress
- Spike
- Soak
- Breakpoint
- Recovery
- Scalability

For the current `api-adapter` question, "how many pods are needed to sustain 100 TPS?", use the step-by-step Chinese runbook:

```text
runbooks/api-adapter-100tps-pod-sizing.zh-CN.md
```

## 1. Pre-Test Checklist

Complete this checklist before each run.

| Check | Required | Status | Notes |
|---|---|---|---|
| Test objective is defined | Yes | TODO | Link to `reports/<test-type>/strategy.md` |
| API base URL is confirmed | Yes | TODO | Environment-specific |
| Application version is recorded | Yes | TODO | Git commit, image tag, or release version |
| Infrastructure shape is recorded | Yes | TODO | Pod count, CPU, memory, DB shape |
| JMeter plan is reviewed | Yes | TODO | `.jmx` path |
| Environment property file is reviewed | Yes | TODO | `.properties` path |
| Test data is ready | Yes | TODO | CSV, payloads, generated data |
| Observability dashboards are ready | Yes | TODO | Grafana/APM/log links |
| Stop conditions are agreed | Yes | TODO | Especially for stress and breakpoint |
| Stakeholders are notified | Optional | TODO | Required for shared environments |

## 2. Required Inputs

Fill these values before running a test.

| Item | Example | Actual |
|---|---|---|
| Test type | spike | TODO |
| Environment | staging | TODO |
| Base URL | `https://api.example.com` | TODO |
| JMeter plan | `test-plans/jmeter/api-adapter-spike-test.jmx` | TODO |
| Properties file | `test-plans/config/staging.properties` | TODO |
| Result directory | `evidence/jmeter-html/api-adapter/spike/api-adapter-spike-2026-06-03-run-01` | TODO |
| Raw JTL file | `evidence/jmeter-html/api-adapter/spike/api-adapter-spike-2026-06-03-run-01/result.jtl` | TODO |

For `api-adapter`, the generated plans are named:

```text
test-plans/jmeter/api-adapter-<test-type>-test.jmx
```

The recommended execution wrapper is:

```bash
test-plans/bin/run-jmeter-api-test.sh api-adapter <test-type> <env> <yyyy-mm-dd> <run-no>
```

## 3. JMeter Plan Requirements

Each JMeter plan should include:

- Thread group or concurrency thread group matching the report strategy.
- HTTP Request Defaults using variables from a properties file.
- HTTP Header Manager.
- Authentication setup if required. Do not send an empty authentication header when the API does not require auth.
- CSV Data Set Config for users, IDs, or payload references.
- Timers for realistic think time if required by the workload model.
- Assertions for status code and critical response fields.
- Backend Listener or external metrics integration if used.
- Summary Report or Simple Data Writer for `.jtl` output.

Avoid GUI listeners during high-load execution because they consume memory.

## 4. Properties File Pattern

Use environment-specific properties rather than hard-coding values in `.jmx`.

Example:

```properties
api_protocol=http
api_host=api.example.com
api_port=80
api_method=POST
api_path=/api/path
load_threads=100
load_ramp_up_seconds=300
load_hold_seconds=1800
load_target_rps=100
connect_timeout_ms=5000
response_timeout_ms=30000
```

Recommended files:

```text
test-plans/config/dev.properties
test-plans/config/staging.properties
test-plans/config/prod-like.properties
```

## 5. Local Non-GUI Execution

Use non-GUI mode for actual execution.

Preferred wrapper command for `api-adapter`:

```bash
test-plans/bin/run-jmeter-api-test.sh api-adapter load staging 2026-06-03 01
```

The wrapper writes `result.jtl`, `jmeter.log`, and `html-report/` to the standard evidence directory.

```bash
jmeter \
  -n \
  -t test-plans/jmeter/api-adapter-spike-test.jmx \
  -q test-plans/config/staging.properties \
  -l evidence/jmeter-html/api-adapter/spike/api-adapter-spike-2026-06-03-run-01/result.jtl \
  -e \
  -o evidence/jmeter-html/api-adapter/spike/api-adapter-spike-2026-06-03-run-01/html-report
```

Recommended JVM options:

```bash
export JVM_ARGS="-Xms2g -Xmx4g -XX:+UseG1GC"
```

For large tests, adjust heap according to the load generator machine size.

## 6. Distributed JMeter Execution

Use distributed execution when one load generator cannot produce enough traffic.

Controller command:

```bash
jmeter \
  -n \
  -t test-plans/jmeter/api-adapter-capacity-test.jmx \
  -q test-plans/config/staging.properties \
  -R <worker-1-ip>,<worker-2-ip>,<worker-3-ip> \
  -l evidence/jmeter-html/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/result.jtl \
  -e \
  -o evidence/jmeter-html/api-adapter/capacity/api-adapter-capacity-2026-06-03-run-01/html-report
```

Worker startup:

```bash
jmeter-server
```

Distributed execution notes:

- Keep JMeter and Java versions identical on all nodes.
- The generated `api-adapter` plans require no extra plugins. Copy plugins only if a future custom plan uses them.
- Copy CSV files, payloads, and property files to all nodes.
- Ensure network ports are open between controller and workers.
- Monitor CPU, memory, network, and open files on all load generators.
- Confirm total generated RPS equals the expected sum across workers.

## 7. Test-Type Execution Guidance

## Baseline

Run first. Use low concurrency and stable traffic.

Record:

- Low-load latency
- Low-load error rate
- Normal resource footprint
- Cache and connection warm-up behavior

Report template: `reports/baseline/report.md`

## Load

Run expected production-like load.

Record:

- Whether SLO is met
- Throughput and latency distribution
- Resource utilization
- Dependency behavior

Report template: `reports/load/report.md`

## Capacity

Increase load step by step.

Record:

- Highest passing step
- First failing step
- Recommended safe operating limit
- Primary bottleneck

For pod sizing, first run capacity with `api-adapter` fixed to 1 pod. The highest passing step is the single-pod maximum safe TPS.

Recommended pod count for a 100 TPS target:

```text
single_pod_recommended_tps = single_pod_max_safe_tps * 0.75
recommended_pods = ceil(100 / single_pod_recommended_tps)
```

After scaling to the recommended pod count, validate with a 100 TPS load test and then a 30-minute soak test.

Report template: `reports/capacity/report.md`

## Stress

Push beyond expected peak.

Record:

- Degradation pattern
- First major warning signal
- Failure mode
- Recovery behavior

Report template: `reports/stress/report.md`

## Spike

Increase traffic sharply, hold briefly, then return to normal.

Record:

- Warm-up load
- Spike-up duration
- Spike concurrency or target RPS
- Spike hold duration
- Recovery duration
- Recovery time to baseline

Report template: `reports/spike/report.md`

## Soak

Run sustained load for hours.

For the current `api-adapter` 100 TPS assessment, soak duration is 30 minutes:

```properties
soak_hold_seconds=1800
```

Record:

- Latency trend over time
- Memory trend
- DB connection trend
- Thread and queue trend
- Error drift
- Restarts

Report template: `reports/soak/report.md`

## Breakpoint

Increase load until hard failure or unacceptable degradation.

Record:

- Last stable point
- First unacceptable point
- Hard failure point
- Stop condition

Report template: `reports/breakpoint/report.md`

## Recovery

Trigger overload, fault, restart, or dependency degradation, then observe recovery.

Record:

- Event time
- Impact window
- Recovery time
- Whether manual intervention was needed

Report template: `reports/recovery/report.md`

## Scalability

Run the same scenario against multiple infrastructure shapes.

Record:

- Infrastructure shape
- Throughput gain
- Latency change
- Cost change
- Scaling efficiency

Report template: `reports/scalability/report.md`

## 8. Evidence Collection

Save raw evidence under `evidence/`.

Recommended naming:

```text
evidence/
  jmeter-html/<api-id>/<test-type>/<run-id>/
    result.jtl
    jmeter.log
    html-report/
  grafana-screenshots/<api-id>/<test-type>/<run-id>/
  logs/<api-id>/<test-type>/<run-id>/
  traces/<api-id>/<test-type>/<run-id>/
  db-snapshots/<api-id>/<test-type>/<run-id>/
```

Minimum evidence for each report:

- JMeter HTML report
- Raw `.jtl`
- JMeter execution log
- Metrics screenshot or export for the exact test window
- Error logs for the exact test window

## 9. During-Test Monitoring

Monitor these signals during execution:

- JMeter load generator CPU, memory, network, disk, and open files
- JMeter active threads and generated throughput
- API latency and error rate
- API CPU, memory, GC, thread pools, and restarts
- DB CPU, slow queries, locks, connection pool usage
- Cache latency, hit rate, evictions
- Queue depth and consumer lag
- External dependency latency and errors

## 10. Stop Conditions

Stop the test if any agreed safety condition is reached.

Examples:

- Error rate exceeds TODO percent for TODO minutes.
- P95 latency exceeds TODO ms for TODO minutes.
- API service restarts repeatedly.
- Database CPU or connection pool is saturated.
- Queue depth grows without recovery.
- Load generator CPU exceeds 85 percent and invalidates results.
- Shared environment impact is detected.

## 11. Post-Test Steps

After each run:

1. Save JMeter `.jtl`, HTML report, and `jmeter.log`.
2. Export or screenshot observability dashboards for the exact time window.
3. Save relevant logs and traces.
4. Copy `reports/<test-type>/report.md` to `reports/<test-type>/<api-id>/<run-id>.md`.
5. Fill the copied run report. Keep `reports/<test-type>/report.md` as the reusable template.
6. Update `reports/by-api/<api-id>.md`.
7. Update `reports/01-overall-results.md` if this run changes the overall picture.
8. Update `analysis/bottlenecks.md` and `analysis/tuning-recommendations.md` if new findings are discovered.

## 12. How to Provide Results for Report Backfill

When asking for report backfill, provide as many of these as possible:

- Test type and run date
- JMeter `.jmx`
- JMeter `.properties`
- JMeter `.jtl`
- JMeter HTML report folder or screenshots
- JMeter command used
- API list and request mix
- Grafana/APM screenshots or exported metrics
- Logs and traces for errors
- Environment and application version
- Any manual observations during the run

If only JMeter output is available, the report can still be filled partially, but bottleneck analysis will be limited.
