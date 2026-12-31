---
name: java-develop
description: >
  Java / Spring Boot development and testing standards — package structure, REST APIs, errors, validation,
  permissions, persistence, Kafka/RabbitMQ messaging, HTTP clients, resilience, caching, security, privacy,
  feature flags, shared libraries, unit/component/integration tests and static analysis. Use before designing,
  writing, changing or explaining ANY Java or Spring Boot code, and when adding or fixing tests, even if no
  production code changes.
---

# Java Development

Standards for writing Java 21 / Spring Boot services. Tests are part of development, not a later step.

## How to use this skill

1. Find every row below that matches the task and **Read those files before writing code or asking clarifying questions**.
   Do not work from memory: this file is only the summary.
2. A topic name in backticks, such as `messaging` §4, means section 4 of `references/messaging.md`. A topic file may point to
   deeper files in `references/<topic>/`; read one only when its "load when" applies.
3. Code templates are in `assets/<topic>/`. Start from them instead of writing the class from scratch.

## Rules that always apply

These are the short form. The full list of 24 non-negotiables is `golden-path` §4 in the `java-review` skill.

- **Tests ship with the code.** Every new or changed behaviour and branch gets a test in the same change. Read `unit-tests` for any
  class, `component-tests` for an endpoint or use case, and `integration-tests` when real database, broker or HTTP behaviour matters.
- **Smallest pattern that fits.** Read `pattern-selection` before adding a layer, client package or abstraction, and ask the
  developer about scale when it says to.
- **Layering:** a controller calls one `*Operation` and holds no business logic; services own transactions.
- **Small classes, no static methods or global state;** collaborators come through the constructor.
- **Errors** are typed domain exceptions built from the `ExceptionMessages` catalogue, never a raw `RuntimeException`.
- **Validation** lives in the validation layer, never as inline `if`/`throw` checks.
- **Authorization** goes through `PermissionsHandler`, never an inline role check.
- **External technology** sits behind a port, and every downstream HTTP service has its own `client/<dep>/` package.
- **Consumers** are idempotent and have a dead-letter topic; events are published through the transactional outbox.
- **Configuration** is bound with `@ConfigurationProperties`; secrets never appear in code or `application.yaml`.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

### Design

| Read | When |
| --- | --- |
| [`api-design`](./references/api-design.md) | When designing a new endpoint or reviewing an existing API. |
| [`async-api-patterns`](./references/async-api-patterns.md) | When an endpoint would run longer than ~2 seconds or must return a job handle instead of blocking. |
| [`code-structure`](./references/code-structure.md) | Before creating or editing ANY Java class, package, controller, service or operation. |
| [`domain-modeling`](./references/domain-modeling.md) | During initial design or when adding a new aggregate to a service. |
| [`feature-flags`](./references/feature-flags.md) | When a change must be toggled at runtime or released dark. |
| [`openapi-first-codegen`](./references/openapi-first-codegen.md) | When the spec should be the single source of truth. |
| [`pattern-selection`](./references/pattern-selection.md) | Before introducing any new layer, pattern, client package or abstraction. |
| [`pluggable-architecture`](./references/pluggable-architecture.md) | Before writing ANY code that talks to an external tool or technology. |
| [`response-layout`](./references/response-layout.md) | When an endpoint must return different field sets on request. For API versions or projections use `response-mapper`. |
| [`response-mapper`](./references/response-mapper.md) | When an API serves several versions or projections. For ?layout= use `response-layout`. |
| [`spring-boot-conventions`](./references/spring-boot-conventions.md) | Whenever a Spring Boot feature is used: configuration properties, profiles, `@Async`, scheduling, caching, pagination, application events. |
| [`strategy-registry-pattern`](./references/strategy-registry-pattern.md) | When several implementations are chosen at runtime by URI, caller, parameter or version. Not for plain validation. |
| [`testable-code-principles`](./references/testable-code-principles.md) | Before writing a new class or when reviewing code quality. Package layout lives in `code-structure`. |

### Build

| Read | When |
| --- | --- |
| [`data-privacy`](./references/data-privacy.md) | Whenever a service processes user data. |
| [`exception-handling`](./references/exception-handling.md) | When throwing, adding or mapping any exception or error response; never throw a raw RuntimeException. |
| [`external-client`](./references/external-client.md) | When a new downstream HTTP dependency or external API is introduced. |
| [`input-validation`](./references/input-validation.md) | When writing or changing any validation rule; no ad-hoc guards. Theory: `validation-pattern`. |
| [`messaging`](./references/messaging.md) | When a service publishes or consumes events or commands (Kafka, RabbitMQ, outbox, dead-letter topic). |
| [`permissions`](./references/permissions.md) | When deciding who may call an endpoint (admins, resource owner, service-account scopes). |
| [`persistence`](./references/persistence.md) | When a service needs durable storage or a new entity, aggregate, migration or query. |
| [`rate-limiting`](./references/rate-limiting.md) | When an endpoint or client call must be throttled. |
| [`resilience-patterns`](./references/resilience-patterns.md) | When a downstream call needs protection from slow or failing dependencies or cascading failures. For rate limiting use `rate-limiting`. |
| [`sdk-publishing`](./references/sdk-publishing.md) | When extracting shared code into its own artifact (client SDK, domain library, in-house starter). |
| [`security-hardening`](./references/security-hardening.md) | When a service exposes a public endpoint or handles sensitive data. |
| [`validation-pattern`](./references/validation-pattern.md) | When deciding how to externalize validation from business code; to write a validator apply `input-validation`. |

### Test and static analysis

| Read | When |
| --- | --- |
| [`adapter-contract-tests`](./references/adapter-contract-tests.md) | When a port gains a new adapter or an adapter changes. |
| [`component-tests`](./references/component-tests.md) | When adding a REST endpoint or use case. |
| [`integration-tests`](./references/integration-tests.md) | When behaviour depends on real downstream semantics that component tests cannot prove. |
| [`static-analysis`](./references/static-analysis.md) | When a repo is created or a lint, format or analysis rule is added or fails. |
| [`unit-tests`](./references/unit-tests.md) | When a class is created or changed in src/main/java, or coverage is below the threshold. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `java-operate`: `cd`, `ci`, `github-actions-ci`, `graceful-shutdown`, `health-indicator`, `local-dev-experience`, `observability`, `request-metrics`, `create-repo`, `project-types`
- `java-review`: `golden-path`, `refactoring-playbook`
- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->
