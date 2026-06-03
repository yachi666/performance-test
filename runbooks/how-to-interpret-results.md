# How to Interpret Results

## Client and Server Comparison

Compare JMeter latency with server-side latency.

| Pattern | Possible Meaning |
|---|---|
| JMeter latency high, server latency normal | Network, TLS, client saturation, DNS, proxy, or load generator issue |
| Both JMeter and server latency high | Application, dependency, database, queue, or infrastructure bottleneck |
| Error rate high but resource usage low | Functional assertion issue, auth issue, throttling, data issue, or dependency failure |
| Throughput flat while concurrency increases | Saturation point has been reached |
| Memory grows throughout soak | Possible memory leak, cache growth, or unbounded queue |

## Capacity Interpretation

Capacity should be reported as the highest load level where all success criteria pass.

Recommended safe operating capacity should usually be lower than the highest passing point to preserve a safety margin.

For `api-adapter` 100 TPS pod sizing:

```text
single_pod_max_safe_tps = highest passing single-pod capacity step
single_pod_recommended_tps = single_pod_max_safe_tps * 0.75
recommended_pods = ceil(100 / single_pod_recommended_tps)
```

Example:

```text
single_pod_max_safe_tps = 75
single_pod_recommended_tps = 75 * 0.75 = 56.25
recommended_pods = ceil(100 / 56.25) = 2
```

The recommended pod count is not accepted until a 100 TPS load test passes with that pod count.

## Spike Interpretation

For spike tests, evaluate:

- Impact during spike
- Error burst size
- Latency peak
- Autoscaling response
- Recovery time
- Whether recovery is automatic

## Soak Interpretation

For soak tests, trends matter more than single values.

Look for:

- Upward latency drift
- Memory growth
- Increasing GC pause
- Connection pool growth or saturation
- Queue buildup
- Increasing error rate over time

For the current `api-adapter` assessment, the soak window is 30 minutes at 100 TPS. Treat it as a stability confirmation for the chosen pod count, not as a substitute for a longer production-readiness soak.

## Pod Sizing Interpretation

If 100 TPS does not pass after scaling to the calculated pod count, identify which pattern applies:

| Pattern | Interpretation |
|---|---|
| All pods have high CPU and latency rises | Add pods or optimize application CPU path |
| Only some pods have high traffic | Load balancing or routing issue |
| API pods look healthy but mock downstream is saturated | Downstream mock is the bottleneck; fix it before retesting |
| API server latency is normal but JMeter latency is high | Network, gateway, proxy, TLS, or load generator issue |
| JMeter CPU exceeds 85% | Load generator saturated; use distributed JMeter |
| Throughput stops increasing as pods increase | Shared bottleneck outside pod count, such as ingress, SHP network, connection pool, or application lock |
