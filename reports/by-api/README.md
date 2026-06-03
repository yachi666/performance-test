# Per-API Performance Reports

This directory summarizes performance results for each independently tested API.

Use `_template.md` as the starting point for each API.

Example files:

```text
get-user-by-id.md
create-order.md
search-items.md
```

Each per-API report should link back to:

- Shared environment: `strategy/05-environment-and-infra.md`
- Shared metrics and SLO: `strategy/07-metrics-and-slo.md`
- Raw test-type execution reports under `reports/<test-type>/<api-id>/<run-id>.md`
- Evidence under `evidence/`
