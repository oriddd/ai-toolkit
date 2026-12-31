---
name: python-operate
description: >
  Python / FastAPI delivery and operations — GitHub Actions CI with uv, Dockerfile, Helm chart, Kubernetes probes
  and migration jobs, graceful shutdown on SIGTERM, structlog logs, OpenTelemetry traces and Prometheus metrics.
  Use when building, deploying, monitoring or running a Python service or worker, or changing its pipeline or
  chart.
---

> ⚠️ **Experimental.** Not yet validated on production projects; conventions may change before promotion to stable.

# Python Operations

Standards for building, deploying and running Python services and workers.

## How to use this skill

1. Find every row below that matches the task and **Read those files before writing code or asking clarifying questions**.
   Do not work from memory: this file is only the summary.
2. A topic name in backticks, such as `python-ci` §1, means section 1 of `references/python-ci.md`. A topic file may point to
   deeper files in `references/<topic>/`; read one only when its "load when" applies.

## Rules that always apply

- **CI runs the same verify sequence as local development** (`python-ci`).
- **Logs** are JSON with correlation IDs; metric labels have low cardinality; no personal data in either.
- **Containers** run as non-root and shut down cleanly on SIGTERM within the grace period.
- **Secrets** never appear in the chart values, the pipeline or the image.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

| Read | When |
| --- | --- |
| [`python-cd`](./references/python-cd.md) | When deploying a Python service or worker to Kubernetes or changing its chart. |
| [`python-ci`](./references/python-ci.md) | When bootstrapping a repo or moving a service onto the standard pipeline. Lint rules live in `python-static-analysis`. |
| [`python-graceful-shutdown`](./references/python-graceful-shutdown.md) | When deploying a Python service or worker to Kubernetes. |
| [`python-observability`](./references/python-observability.md) | When creating a service or when production issues cannot be debugged. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `python-develop`: `python-error-handling`, `python-external-client`, `python-input-validation`, `python-messaging`, `python-persistence`, `python-security`, `python-code-structure`, `python-fastapi-conventions`, `python-integration-tests`, `python-static-analysis`, `python-unit-tests`
- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->
