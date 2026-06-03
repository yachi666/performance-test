# End-to-End Architecture

## Architecture Diagram

The current performance test targets `api-adapter`, a forwarding API deployed on SHP, the company's internal Kubernetes-based Service Host Platform.

![api-adapter performance test architecture](assets/api-adapter-performance-architecture.svg)

PNG export for tools that do not render SVG:

```text
strategy/assets/api-adapter-performance-architecture.png
```

## Current Test Architecture

```text
Test VM
  -> api-adapter
  -> mock downstream HTTP service
  -> api-adapter
  -> Test VM
```

## Components

| Component | Role | Deployment Location | Notes |
|---|---|---|---|
| Test VM | Load generation host | Outside SHP | One Linux VM server, hostname `HKL33` |
| JMeter | Load generation tool | Test VM `HKL33` | JMeter version `5.6.3`; executes one API and one test type at a time |
| SHP | Service Host Platform | Internal platform | Company internal Kubernetes platform where APIs are deployed |
| `api-adapter` | Performance test target API | SHP | Accepts HTTP requests and forwards them to the configured downstream API |
| Mock downstream HTTP service | Downstream API mock | SHP | Exposes one empty HTTP endpoint and returns immediately after receiving a request |

## Traffic Flow

1. JMeter runs on the test VM.
2. JMeter sends HTTP requests to `api-adapter`.
3. `api-adapter` receives the HTTP request.
4. `api-adapter` forwards the request to the configured downstream API.
5. In this performance test scenario, the downstream API is a mock HTTP service.
6. The mock service has only one empty HTTP endpoint and returns immediately.
7. `api-adapter` receives the mock response and returns the result to the test VM.

## Test Intent

The mock downstream service intentionally minimizes downstream processing cost. This makes the test focus on:

- HTTP request handling in `api-adapter`
- Forwarding overhead from `api-adapter` to the downstream service
- SHP runtime behavior for the target API and mock service
- Network path between the test VM, SHP, `api-adapter`, and the mock service

This scenario should not be interpreted as a full end-to-end business dependency test because the downstream service is mocked.

## Runtime Components

| Component | Description | Owner | Metrics Source |
|---|---|---|---|
| Test VM `HKL33` | Linux VM server running JMeter load generation | TODO | Test VM system metrics, JMeter logs |
| JMeter `5.6.3` | Generates HTTP requests and records client-side latency/error metrics | TODO | JMeter `.jtl`, HTML report, `jmeter.log` |
| SHP | Internal Kubernetes platform hosting the APIs | TODO | SHP / Kubernetes / platform metrics |
| `api-adapter` | Target API under performance test | TODO | Service metrics, logs, traces, pod metrics |
| Mock downstream HTTP service | Empty HTTP endpoint used to isolate forwarding behavior | TODO | Service metrics, logs, pod metrics |

## Network and Region Assumptions

TODO: Record the test VM location, SHP cluster/region, namespace, ingress or service endpoint, DNS, TLS, network policy, and firewall assumptions.

Current known assumptions:

- `api-adapter` is deployed on SHP.
- The mock downstream HTTP service is deployed on SHP.
- The mock downstream service returns immediately after receiving the request.
- The downstream service is intentionally mocked for this scenario.
- Load is generated from one Linux VM server, hostname `HKL33`.
- The load generator uses JMeter `5.6.3`.
