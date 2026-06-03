# Environment and Infrastructure

## Test Environment

| Item | Value |
|---|---|
| Environment name | TODO |
| Base URL | TODO |
| Application version | v0.0.1 |
| Deployment date | TODO |
| Region / zone | TODO |
| Test window | TODO |

## Service Infrastructure

| Component | Instance / Pod Count | CPU | Memory | Autoscaling | Notes |
|---|---:|---:|---:|---|---|
| `api-adapter` | TODO | TODO | TODO | TODO | Target API under performance test |
| Mock downstream HTTP service | TODO | TODO | TODO | TODO | Empty HTTP endpoint, returns immediately |
| SHP platform components | TODO | TODO | TODO | TODO | Internal Kubernetes platform hosting both services |

## Deployment Platform

| Item | Value |
|---|---|
| Platform name | SHP |
| Platform meaning | Service Host Platform |
| Platform type | Company internal Kubernetes platform |
| Target API deployment | `api-adapter` on SHP |
| Downstream mock deployment | Mock HTTP service on SHP |
| Current downstream behavior | Empty HTTP endpoint, immediate response |

## Load Generator Infrastructure

| Item | Value |
|---|---|
| Hostname | HKL33 |
| Operating system | Linux |
| Machine type | VM server |
| Number of load generators | 1 |
| JMeter version | 5.6.3 |
| Java version | TODO |
| CPU / memory | TODO |
| Network location | TODO |
| Max expected generated RPS | TODO |

## Observability Sources

| Source | URL / Location | Data Collected |
|---|---|---|
| Grafana / metrics | TODO | TODO |
| APM / traces | TODO | TODO |
| Logs | TODO | TODO |
| Cloud metrics | TODO | TODO |
| Database monitoring | TODO | TODO |
