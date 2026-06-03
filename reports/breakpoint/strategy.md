# Breakpoint Test Strategy

## Objective

Identify the point where the API becomes unavailable, fails hard, or no longer provides acceptable behavior.

## Recommended Load Profile

Increase load until a clear stop condition is reached.

| Step | Duration | Concurrent Users | Ramp-up | Target RPS | Stop Condition |
|---|---:|---:|---:|---:|---|
| Step 1 | TODO | TODO | TODO | TODO | TODO |
| Step 2 | TODO | TODO | TODO | TODO | TODO |
| Step N | TODO | TODO | TODO | TODO | Error rate, timeout, crash, or saturation threshold |

## Safety Rules

- Use non-production or explicitly approved production-like environments.
- Define stop conditions before execution.
- Have rollback, scale-down, and cleanup steps ready.

