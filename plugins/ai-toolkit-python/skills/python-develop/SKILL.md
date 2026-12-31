---
name: python-develop
description: >
  Python / FastAPI development and testing standards — src layout, layering, routers, settings, typed errors,
  pydantic validation, SQLAlchemy and Alembic persistence, httpx clients, JWT security, Kafka messaging with an
  outbox, pytest unit and integration tests, ruff and mypy. Use before designing, writing, changing or explaining
  ANY Python service code, and when adding or fixing tests, even if no production code changes.
---

> ⚠️ **Experimental.** Not yet validated on production projects; conventions may change before promotion to stable.

# Python Development

Standards for writing Python 3.14 (3.12+) / FastAPI services. Tests are part of development, not a later step.

## How to use this skill

1. Find every row below that matches the task and **Read those files before writing code or asking clarifying questions**.
   Do not work from memory: this file is only the summary.
2. A topic name in backticks, such as `python-messaging` §1, means section 1 of `references/python-messaging.md`. A topic file may point to
   deeper files in `references/<topic>/`; read one only when its "load when" applies.

## Rules that always apply

- **Tests ship with the code.** Every new or changed behaviour gets a test in the same change. Read `python-unit-tests` for any
  module, and `python-integration-tests` when real database or broker behaviour matters.
- **Smallest pattern that fits;** do not over-engineer.
- **Thin `api/` layer:** parse, call one operation, return a model. No `fastapi` imports in `services/`.
- **Inject collaborators** through `__init__`; no module-level mutable state, clients or `os.environ` reads in services.
- **Errors** are typed domain errors mapped in one handler; no `HTTPException` in services.
- **Validation** lives in pydantic models and rule objects, never as inline `if`/`raise` guards.
- **One commit boundary:** the operation or unit of work commits, never a repository.
- **Fix the cause of a lint or type error;** no blanket `# noqa` or `# type: ignore`.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

### Design

| Read | When |
| --- | --- |
| [`python-code-structure`](./references/python-code-structure.md) | Before creating or editing ANY Python module, package, service or use case in a FastAPI, worker or CLI service. |
| [`python-fastapi-conventions`](./references/python-fastapi-conventions.md) | When adding or changing an endpoint, router, dependency or app factory. Layout lives in `python-code-structure`. |

### Build

| Read | When |
| --- | --- |
| [`python-error-handling`](./references/python-error-handling.md) | When raising, adding or mapping any exception or error response. For request validation use `python-input-validation`. |
| [`python-external-client`](./references/python-external-client.md) | When a service starts calling another HTTP API or an existing client is changed. |
| [`python-input-validation`](./references/python-input-validation.md) | When adding or changing any validation rule; never ad-hoc if/raise guards in routers or services. |
| [`python-messaging`](./references/python-messaging.md) | When a Python service publishes or consumes domain events. |
| [`python-persistence`](./references/python-persistence.md) | When adding storage, an entity, a migration or a query. |
| [`python-security`](./references/python-security.md) | When an endpoint needs authn/authz, a service handles untrusted input or secrets, or before exposing a service. |

### Test and static analysis

| Read | When |
| --- | --- |
| [`python-integration-tests`](./references/python-integration-tests.md) | When behaviour depends on real database or broker semantics that fakes cannot prove. |
| [`python-static-analysis`](./references/python-static-analysis.md) | When a repo is created, a tool is configured, or a lint or type error needs resolving. |
| [`python-unit-tests`](./references/python-unit-tests.md) | When a module is created or a behaviour changes. Real DB/broker tests live in `python-integration-tests`. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `python-operate`: `python-cd`, `python-ci`, `python-graceful-shutdown`, `python-observability`
- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->
