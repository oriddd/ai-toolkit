---
name: java-operate
description: >
  Java / Spring Boot delivery and operations — create a brand-new service repository, choose the project type,
  Jenkins or GitHub Actions CI, Dockerfile, Helm chart and Kubernetes deployment, logs, traces and Micrometer
  metrics, readiness checks, graceful shutdown, local development setup. Use when creating a new Java service or
  repository, or when building, deploying, monitoring or running one.
---

# Java Operations

Standards for creating, building, deploying and running Java 21 / Spring Boot services.

## How to use this skill

1. Find every row below that matches the task and **Read those files before writing code or asking clarifying questions**.
   Do not work from memory: this file is only the summary.
2. A topic name in backticks, such as `observability` §1, means section 1 of `references/observability.md`. A topic file may point to
   deeper files in `references/<topic>/`; read one only when its "load when" applies.
3. Code templates are in `assets/<topic>/`. Start from them instead of writing the class from scratch.

## Rules that always apply

- **New repository:** read `project-types` first, then `create-repo`. Ask its questions before generating anything. Never use
  `create-repo` on an existing repository.
- **One CI system per repository:** `ci` (Jenkins) or `github-actions-ci`, never both.
- **Logs** are JSON with correlation IDs; metric tags have low cardinality; no personal data in either.
- **Graceful shutdown** is enabled and covered by a test in every service.
- **Secrets** never appear in the chart values, the pipeline or the image.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

### Run

| Read | When |
| --- | --- |
| [`cd`](./references/cd.md) | When adding or changing the Kubernetes / Helm deployment of a service. |
| [`ci`](./references/ci.md) | When bootstrapping a repo or moving a service onto a standard Jenkins pipeline. For GitHub Actions use `github-actions-ci`. |
| [`github-actions-ci`](./references/github-actions-ci.md) | When the repo builds on GitHub Actions; do not also load `ci` (Jenkins) — pick one per repo. |
| [`graceful-shutdown`](./references/graceful-shutdown.md) | When a new service is created or a rolling update shows 5xx spikes. |
| [`health-indicator`](./references/health-indicator.md) | When adding a readiness check for a downstream dependency. |
| [`local-dev-experience`](./references/local-dev-experience.md) | When a repo is created or local setup is slow or unreliable. |
| [`observability`](./references/observability.md) | When a new service is created or production issues cannot be debugged. Per-endpoint timers live in `request-metrics`. |
| [`request-metrics`](./references/request-metrics.md) | When adding a timed, domain-meaningful endpoint metric. General logs, traces and metrics wiring is `observability`. |

### New repository

| Read | When |
| --- | --- |
| [`create-repo`](./references/create-repo.md) | Only to create a brand-new repository, never to change an existing one. |
| [`project-types`](./references/project-types.md) | As the entry point before invoking `create-repo`. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `java-develop`: `data-privacy`, `exception-handling`, `external-client`, `input-validation`, `messaging`, `permissions`, `persistence`, `rate-limiting`, `resilience-patterns`, `sdk-publishing`, `security-hardening`, `validation-pattern`, `api-design`, `async-api-patterns`, `code-structure`, `domain-modeling`, `feature-flags`, `openapi-first-codegen`, `pattern-selection`, `pluggable-architecture`, `response-layout`, `response-mapper`, `spring-boot-conventions`, `strategy-registry-pattern`, `testable-code-principles`, `adapter-contract-tests`, `component-tests`, `integration-tests`, `static-analysis`, `unit-tests`
- `java-review`: `golden-path`, `refactoring-playbook`
- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->
