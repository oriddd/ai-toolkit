# Skills Index

Ten vendor-neutral skills for Java 21 / Spring Boot, Python and React Native, plus language-neutral ones. They need only public
dependencies (Maven Central, PyPI, npm) and any OCI registry.

| Plugin | Skills | Also contains |
| --- | --- | --- |
| `ai-toolkit-java` | `java-develop` (design, build and test), `java-review`, `java-operate` | task agents, routing hook |
| `ai-toolkit-python` (experimental) | `python-develop`, `python-operate` | task agents, routing hook |
| `ai-toolkit-react-native` (experimental) | `react-native-develop`, `react-native-operate` | task agents, routing hook |
| `ai-toolkit-general` | `completion-gate`, `delivery-workflow`, `project-docs` | `update-context` agent, commit guard hook |

Each skill has a short `SKILL.md` with the rules that always apply and a table of **topics**. A topic is one file under
`references/`, read only when the task needs it. The tables below list every topic. See also [`REGISTRY.md`](./REGISTRY.md)
(generated index), [`AUTHORING.md`](./AUTHORING.md) (how to write a topic) and [`BACKEND_GUILD.md`](./BACKEND_GUILD.md)
(the MUST / SHOULD / MAY bundle for Java).

## Java and general topics

| Topic | Purpose |
| --- | --- |
| **Meta** | |
| [`project-types`](../plugins/ai-toolkit-java/skills/java-operate/references/project-types.md) | **Entry point.** Picks the right combination of skills for the kind of project (sync REST / event-driven / scheduler / library / monolith-with-bones) and pre-fills `create-repo`. |
| [`create-repo`](../plugins/ai-toolkit-java/skills/java-operate/references/create-repo.md) | **HITL** end-to-end scaffolder that orchestrates the skills below to bootstrap a new repository. |
| [`refactoring-playbook`](../plugins/ai-toolkit-java/skills/java-review/references/refactoring-playbook.md) | Step-by-step migrations from common anti-patterns to canonical patterns shipped by the other skills. |
| **Documentation** | |
| [`context-maintenance`](../plugins/ai-toolkit-general/skills/project-docs/references/context-maintenance.md) | Maintain project context documentation (architecture, standards, progress) for AI assistants and team members. |
| [`uml-diagram`](../plugins/ai-toolkit-general/skills/project-docs/references/uml-diagram.md) | Create and maintain Mermaid diagrams to visualize system architecture and interaction flows. Renders natively on GitHub / GitLab without external tools. |
| [`documentation-and-adr`](../plugins/ai-toolkit-general/skills/project-docs/references/documentation-and-adr.md) | README / CONTRIBUTING / ARCHITECTURE + C4 diagrams (Mermaid by default, PlantUML optional) + Architecture Decision Records under `docs/adr/`. |
| **Architecture & code** | |
| [`pluggable-architecture`](../plugins/ai-toolkit-java/skills/java-develop/references/pluggable-architecture.md) | **Cross-cutting policy.** Every external technology (cache, DB dialect, metrics backend, broker, …) sits behind a project-owned port and is supplied by vendor adapters selected/composed purely by configuration — swap or multi-provider by config, never by editing business logic. ArchUnit-enforced. |
| [`testable-code-principles`](../plugins/ai-toolkit-java/skills/java-develop/references/testable-code-principles.md) | **Foundational.** LEGO Bricks principle (small, focused, self-explanatory), SDK-like design (document through names not comments), SOLID → testability mapping, avoiding anti-patterns (static methods, global state, hidden side effects). Reference for all code and quality reviews. |
| [`golden-path`](../plugins/ai-toolkit-java/skills/java-review/references/golden-path.md) | The Java / Spring Boot golden path: apply-order and the 24 non-negotiables (generated from `BACKEND_GUILD.md`). |
| [`pattern-selection`](../plugins/ai-toolkit-java/skills/java-develop/references/pattern-selection.md) | Choose the smallest pattern that fits — prevents over-engineering (generated from `PATTERN_SELECTION_GUIDE.md`). |
| [`parallel-delegation`](../plugins/ai-toolkit-general/skills/delivery-workflow/references/parallel-delegation.md) | When and how to hand independent work to subagents in parallel — what to delegate, file ownership, writing the brief, verifying results. |
| [`strategy-registry-pattern`](../plugins/ai-toolkit-java/skills/java-develop/references/strategy-registry-pattern.md) | **Foundational.** Pluggable, extensible behaviour via Strategy + Registry + Handler/Filter — add a new behaviour by adding one strategy class, never by editing the dispatcher (Open/Closed). Handler-based (sync) and Filter-based (request-scoped) variations. Referenced by `response-layout`, `response-mapper`, `request-metrics`, `permissions`. |
| [`validation-pattern`](../plugins/ai-toolkit-java/skills/java-develop/references/validation-pattern.md) | **Foundational.** Declarative input validation with separation of concerns — Jakarta `ConstraintValidator` (field/param) + Spring `Validator` (object/cross-field) + domain rule beans + `ValidationConfig`. Referenced by `input-validation`. |
| [`code-structure`](../plugins/ai-toolkit-java/skills/java-develop/references/code-structure.md) | Package layout, SOLID mapping, lego sub-interface trick, composition-over-inheritance + Tell-Don't-Ask + Law of Demeter, immutability + visibility, ArchUnit enforcement, 12-pattern catalogue with anti-patterns. |
| [`domain-modeling`](../plugins/ai-toolkit-java/skills/java-develop/references/domain-modeling.md) | DDD tactical patterns — Bounded Context, Aggregate Root, Value Object, Domain Event, Domain Service, Repository, Anti-Corruption Layer, Specification. |
| [`spring-boot-conventions`](../plugins/ai-toolkit-java/skills/java-develop/references/spring-boot-conventions.md) | Canonical Spring Boot 3 idioms (typed `@ConfigurationProperties`, profiles, `@Conditional*`, validation, springdoc, `Pageable`, `@Async`, **`@Scheduled` §7b**, caching, idempotency, events, `RestClient`, `Clock`). |
| [`data-privacy`](../plugins/ai-toolkit-java/skills/java-develop/references/data-privacy.md) | Handle PII and GDPR: field-level encryption, masking in logs, data retention (TTL), right-to-be-forgotten, and auditing. |
| [`feature-flags`](../plugins/ai-toolkit-java/skills/java-develop/references/feature-flags.md) | Decouple deployment from release: Release, Experiment, Ops, and Permission toggles; structural toggles with `@ConditionalOnProperty`. |
| [`resilience-patterns`](../plugins/ai-toolkit-java/skills/java-develop/references/resilience-patterns.md) | Bulkhead, Circuit Breaker, adaptive concurrency limits, and fallback strategies using Resilience4j. |
| [`api-design`](../plugins/ai-toolkit-java/skills/java-develop/references/api-design.md) | REST resource modelling, status code catalogue, versioning, pagination + filtering + sorting, deprecation headers, **multipart endpoints (§6b)**, OpenAPI-first vs code-first. |
| [`async-api-patterns`](../plugins/ai-toolkit-java/skills/java-develop/references/async-api-patterns.md) | Handle long-running operations: Submit-Poll-Result, Webhooks with HMAC signing, and Server-Sent Events (SSE). |
| [`response-layout`](../plugins/ai-toolkit-java/skills/java-develop/references/response-layout.md) | Layout query parameter (`?layout=summary/detailed/full`) support — `LayoutHandler` resolves the layout, routes via a registry to a `LayoutStrategy`, returns a tailored DTO. Add a layout by adding one strategy. Application of `strategy-registry-pattern`. |
| [`response-mapper`](../plugins/ai-toolkit-java/skills/java-develop/references/response-mapper.md) | API versioning & response projection mapping — `MapperHandler` resolves the target version/projection (Accept header / URI / query param), routes via a registry to a `MapperStrategy`, returns a version-specific DTO. Add a version by adding one strategy. Application of `strategy-registry-pattern`. |
| [`openapi-first-codegen`](../plugins/ai-toolkit-java/skills/java-develop/references/openapi-first-codegen.md) | Drive controllers and DTOs from `api.yaml` via `openapi-generator-maven-plugin` — controllers implement generated `<Resource>Api`, generated DTOs never leak past the controller, generated sources excluded from coverage / static analysis. |
| [`exception-handling`](../plugins/ai-toolkit-java/skills/java-develop/references/exception-handling.md) | Domain exception hierarchy + `ExceptionMessages` + `@RestControllerAdvice` → RFC 9457 `ProblemDetail`. |
| [`input-validation`](../plugins/ai-toolkit-java/skills/java-develop/references/input-validation.md) | Custom Jakarta `ConstraintValidator` (annotation-driven, Spring-bean-aware, parameter/field level) and Spring `Validator` (object/cross-field level) with reusable domain rule beans, custom violation messages, `@InitBinder` registration, and test patterns. |
| [`permissions`](../plugins/ai-toolkit-java/skills/java-develop/references/permissions.md) | Pluggable Strategy + Handler authorization with `CallerContextResolver` / `ResourceAuthorizationSource` SPIs. |
| [`graceful-shutdown`](../plugins/ai-toolkit-java/skills/java-operate/references/graceful-shutdown.md) | `server.shutdown=graceful` + K8s `terminationGracePeriodSeconds` + executor / consumer / pool drain. |
| **External boundaries** | |
| [`external-client`](../plugins/ai-toolkit-java/skills/java-develop/references/external-client.md) | Consumer side of the lego brick — five-layer SDK-style sub-package (`*Service` facade → `*CoreService` orchestrator → `*Client` transport, `handler/request` with `*RequestBuilder` + `*FilterMapBuilder`, `handler/response` with `*ResponseParser` + `*ResponseVerifier`, `constant/*Constants`). |
| [`sdk-publishing`](../plugins/ai-toolkit-java/skills/java-develop/references/sdk-publishing.md) | Producer side — turn an internal module into a Spring Boot starter (auto-config with `@ConditionalOnMissingBean` defaults, configuration metadata, SemVer + deprecation). |
| [`messaging`](../plugins/ai-toolkit-java/skills/java-develop/references/messaging.md) | Async messaging (Kafka / RabbitMQ): immutable events, transactional outbox, idempotent consumer, DLQ, schema evolution. |
| [`rate-limiting`](../plugins/ai-toolkit-java/skills/java-develop/references/rate-limiting.md) | Protect from abuse: token bucket, sliding window; local enforcement (Bucket4j, Resilience4j) and distributed limiting (Redis). |
| [`persistence`](../plugins/ai-toolkit-java/skills/java-develop/references/persistence.md) | Spring Data JPA + **Flyway (§3)** forward-only migrations + `@Version` optimistic locking + auditing + Specification pattern + transaction boundaries + N+1 prevention. |
| **Build, deploy, operate** | |
| [`ci`](../plugins/ai-toolkit-java/skills/java-operate/references/ci.md) | Vendor-neutral Jenkins declarative pipeline + Dockerfile + Maven `pom.xml`. |
| [`github-actions-ci`](../plugins/ai-toolkit-java/skills/java-operate/references/github-actions-ci.md) | Same contract as `ci` but for GitHub Actions (build / image / release / Trivy / cosign / SBOM / Dependabot). |
| [`cd`](../plugins/ai-toolkit-java/skills/java-operate/references/cd.md) | Vendor-neutral hardened Helm chart. |
| [`health-indicator`](../plugins/ai-toolkit-java/skills/java-operate/references/health-indicator.md) | **HITL** — Spring Boot Actuator readiness `HealthIndicator` for any downstream dependency. |
| [`observability`](../plugins/ai-toolkit-java/skills/java-operate/references/observability.md) | Three pillars: Micrometer + Prometheus metrics, JSON logs with MDC, OpenTelemetry traces; SLI/SLO contract; dashboards-as-code. |
| [`request-metrics`](../plugins/ai-toolkit-java/skills/java-operate/references/request-metrics.md) | Per-request domain metrics: `OncePerRequestFilter` measures latency, `MetricNameResolver` routes by URI regex, pluggable `MetricsRecorder` per use case (Strategy + Registry), `parser/` extracts structured tags (method, status, clientId, domain tags), `MetricsTimerHelper` publishes SLO-bucketed Timers. Add a new metric by adding one recorder. |
| [`security-hardening`](../plugins/ai-toolkit-java/skills/java-develop/references/security-hardening.md) | OWASP Top 10 mitigations, CORS, rate limiting, secrets management, dependency scanning, image signing, security headers, actuator lockdown. |
| **Quality** | |
| [`unit-tests`](../plugins/ai-toolkit-java/skills/java-develop/references/unit-tests.md) | JUnit 5 + Mockito + AssertJ + Test Data Builders + parameterized variants + `MockedStatic` + PIT mutation testing + ArchUnit + WireMock / MockWebServer + optional jqwik. |
| [`component-tests`](../plugins/ai-toolkit-java/skills/java-develop/references/component-tests.md) | Spring Boot component tests with deterministic boundary fakes, opt-out `@TestConfiguration`s, JWT post-processors for secured paths, JsonPath, snapshot/golden-file pattern. |
| [`integration-tests`](../plugins/ai-toolkit-java/skills/java-develop/references/integration-tests.md) | Testcontainers (Postgres / Kafka / MinIO / LocalStack) + Surefire / Failsafe split + WireMock + Pact / Spring Cloud Contract. |
| [`static-analysis`](../plugins/ai-toolkit-java/skills/java-develop/references/static-analysis.md) | Spotless + SpotBugs + FindSecBugs + Error-Prone + NullAway + optional Sonar. |
| [`java-review`](../plugins/ai-toolkit-java/skills/java-review/SKILL.md) | SOLID / clean-code / testability audit with **48 items** (checks 1–30, sub-checks 9a–9e, thresholds F21–F33) including testability anti-patterns (static methods, global state), positive & negative test coverage, and quantitative thresholds (complexity ≤ 10, method ≤ 30 LOC, mutation score ≥ 75 %, …). |
| [`adapter-contract-tests`](../plugins/ai-toolkit-java/skills/java-develop/references/adapter-contract-tests.md) | TCK-style shared abstract test suite per port, run against every adapter so swapping a provider cannot change business behaviour — proves the lego-brick contract. |
| **Lifecycle** | |
| [`git-commit-conventions`](../plugins/ai-toolkit-general/skills/delivery-workflow/references/git-commit-conventions.md) | Conventional Commit prefixes, small single-purpose commits, every commit compiles on its own, subject/body rules, commit-msg hook + interactive rebase clean-up, squash-vs-preserve policy for PRs. |
| [`pr-description`](../plugins/ai-toolkit-general/skills/delivery-workflow/references/pr-description.md) | Write and update pull request descriptions — structured sections (Problem, Solution, Key Changes, Testing, Notes), updated on any git host (GitHub, GitLab, Azure DevOps, Bitbucket) without clobbering concurrent edits, checklist for completeness. |
| [`release-versioning`](../plugins/ai-toolkit-general/skills/delivery-workflow/references/release-versioning.md) | Conventional Commits + SemVer + `release-please` / `semantic-release` + CHANGELOG generation + deprecation policy. |
| [`local-dev-experience`](../plugins/ai-toolkit-java/skills/java-operate/references/local-dev-experience.md) | `docker-compose.yml` for deps, `Makefile`, `.devcontainer`, `.editorconfig`, pre-commit hooks. |

## Definition of done (language-neutral)

`ai-toolkit-general` is installed with every language plugin. Its best-effort hook asks for confirmation before commits, pushes, tags, stashes, history rewrites, GitHub writes and package publishing (see `setup/claude-code/README.md` for the full list and what it cannot see).

| Topic | Plugin | Purpose |
| --- | --- | --- |
| [`completion-gate`](../plugins/ai-toolkit-general/skills/completion-gate/SKILL.md) | `ai-toolkit-general` | The definition of done for any implementation task — never commit or push until the user asks, then before reporting done prove the build passes, all tests pass, static analysis is clean, the diff meets the language standards, changed code is meaningfully covered with no redundant tests, hygiene is clean and the Sonar gate passes, with evidence for each. |
| [`code-hygiene`](../plugins/ai-toolkit-general/skills/completion-gate/references/code-hygiene.md) | `ai-toolkit-general` | Keep a diff minimal and self-explanatory — no comments or docs that restate the code, no dead code, no speculative abstraction, no unrelated churn, and no redundant or meaningless tests. |
| [`sonar-quality-gate`](../plugins/ai-toolkit-general/skills/completion-gate/references/sonar-quality-gate.md) | `ai-toolkit-general` | Run the project's SonarQube/SonarCloud analysis on your change and drive the new-code quality gate to green — bugs, vulnerabilities, code smells, security hotspots, duplication and coverage — without suppressing findings, and report honestly when Sonar cannot be reached. |

## Python (experimental)

Language pilot — see [`LANGUAGE_CONTRACT.md`](./LANGUAGE_CONTRACT.md).

| Topic | Plugin | Purpose |
| --- | --- | --- |
| [`python-code-structure`](../plugins/ai-toolkit-python/skills/python-develop/references/python-code-structure.md) | `ai-toolkit-python` | Apply the canonical Python 3.14 (3.12+) service layout (src layout, api/operations/services/clients/models/config layers, pydantic-settings, constructor injection, one-way dependency direction) where every module is a small single-purpose LEGO brick named so it documents itself. |
| [`python-fastapi-conventions`](../plugins/ai-toolkit-python/skills/python-develop/references/python-fastapi-conventions.md) | `ai-toolkit-python` | Apply FastAPI conventions for a REST service — thin routers, Depends-based injection, explicit response models, one pagination contract, problem+json error responses, URL conventions and lifespan-managed resources. |
| [`python-error-handling`](../plugins/ai-toolkit-python/skills/python-develop/references/python-error-handling.md) | `ai-toolkit-python` | Wire a clean error contract for a FastAPI service — a typed exception hierarchy, a static error-code and message catalogue, and ONE exception handler mapping every error to an RFC 9457 application/problem+json response. |
| [`python-input-validation`](../plugins/ai-toolkit-python/skills/python-develop/references/python-input-validation.md) | `ai-toolkit-python` | Implement all input validation in a Python service with pydantic v2 — Field constraints and validated types for per-field rules, model validators for cross-field rules, injectable rule objects for rules that need data or collaborators, custom messages, and a single validation layer. |
| [`python-persistence`](../plugins/ai-toolkit-python/skills/python-develop/references/python-persistence.md) | `ai-toolkit-python` | Wire the persistence layer of a Python service with SQLAlchemy 2.0 (typed Mapped models, async sessions) and Alembic migrations — repository per aggregate behind a Protocol, a single transaction/unit-of-work boundary, optimistic locking, and ORM models that never leak past the repository. |
| [`python-external-client`](../plugins/ai-toolkit-python/skills/python-develop/references/python-external-client.md) | `ai-toolkit-python` | Call another HTTP API from a Python service — one httpx.AsyncClient per dependency with explicit timeouts, a Protocol port, tenacity retries for idempotent calls only, mapping of every outcome to typed domain errors, and respx tests. |
| [`python-security`](../plugins/ai-toolkit-python/skills/python-develop/references/python-security.md) | `ai-toolkit-python` | Secure a FastAPI service — JWT bearer authentication in one dependency, scope and object-level authorization, OWASP API basics, secrets via pydantic-settings, CORS, docs exposure and dependency auditing. |
| [`python-messaging`](../plugins/ai-toolkit-python/skills/python-develop/references/python-messaging.md) | `ai-toolkit-python` | Publish and consume domain events reliably from a Python service — transactional outbox in the use case's unit of work, a SKIP LOCKED relay, an idempotent consumer keyed by event id, bounded retries and a dead-letter topic (aiokafka). |
| [`python-integration-tests`](../plugins/ai-toolkit-python/skills/python-develop/references/python-integration-tests.md) | `ai-toolkit-python` | Test a Python service against real infrastructure with testcontainers-python (PostgreSQL, Redis, Kafka, ...) and strict pytest-marker segregation between unit and integration suites, including Alembic migration checks and full-app API tests. |
| [`python-static-analysis`](../plugins/ai-toolkit-python/skills/python-develop/references/python-static-analysis.md) | `ai-toolkit-python` | Mechanically enforce style and catch bug classes in Python — ruff (lint + format), mypy --strict, pre-commit hooks and one pyproject.toml configuration, all wired so any violation breaks the build and cannot be skipped. |
| [`python-unit-tests`](../plugins/ai-toolkit-python/skills/python-develop/references/python-unit-tests.md) | `ai-toolkit-python` | Write meaningful pytest unit tests for Python services — positive, negative and edge cases, `method_condition_expectedResult` naming, fixtures, hand-written fakes at the boundary instead of mocking the class under test, parametrize for tables, and a coverage threshold that fails the build. |
| [`python-ci`](../plugins/ai-toolkit-python/skills/python-operate/references/python-ci.md) | `ai-toolkit-python` | Generate the Continuous Integration setup for a Python 3.14 (3.12+) service — a GitHub Actions workflow using uv with dependency caching and separate lint, type, unit and integration gates, plus a multi-stage, non-root, reproducible Dockerfile. |
| [`python-graceful-shutdown`](../plugins/ai-toolkit-python/skills/python-operate/references/python-graceful-shutdown.md) | `ai-toolkit-python` | Drain a FastAPI service and its worker on Kubernetes pod termination — uvicorn SIGTERM drain and `--timeout-graceful-shutdown`, preStop sleep, grace-period budget, lifespan closing tasks/clients/pools, SIGTERM-aware worker entrypoint. |
| [`python-cd`](../plugins/ai-toolkit-python/skills/python-operate/references/python-cd.md) | `ai-toolkit-python` | Helm chart for a Python service on Kubernetes: api and worker Deployments, Alembic migration hook Job, hardened pods, probes, HPA/PDB, ServiceMonitor, NetworkPolicy. |
| [`python-observability`](../plugins/ai-toolkit-python/skills/python-operate/references/python-observability.md) | `ai-toolkit-python` | Wire the three observability pillars into a Python/FastAPI service — structlog JSON logs with contextvars correlation IDs, OpenTelemetry distributed traces, and prometheus-client metrics with low-cardinality labels. |

## React Native (experimental)

Language pilot — see [`LANGUAGE_CONTRACT.md`](./LANGUAGE_CONTRACT.md).

| Topic | Plugin | Purpose |
| --- | --- | --- |
| [`react-native-code-structure`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-code-structure.md) | `ai-toolkit-react-native` | Apply the canonical React Native feature-based folder layout, TypeScript strict config, path aliases, dependency direction and naming (screens, components, hooks, services, api) when creating or refactoring an app. |
| [`react-native-state-and-data`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-state-and-data.md) | `ai-toolkit-react-native` | Apply the canonical data layer for React Native, with server state in TanStack Query behind a single api-client layer, client state in Zustand, query-key conventions, optimistic updates and an offline/retry stance. |
| [`react-native-error-handling`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-error-handling.md) | `ai-toolkit-react-native` | Wire a clean error contract for a React Native app, with a typed AppError hierarchy, a message catalogue, API-error-to-AppError mapping in exactly one place, error boundaries and a reporting hook. |
| [`react-native-input-validation`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-input-validation.md) | `ai-toolkit-react-native` | Implement all input validation in a React Native app with zod schemas in a validation layer, react-hook-form integration, cross-field rules and schemas shared with API types. |
| [`react-native-security`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-security.md) | `ai-toolkit-react-native` | Apply mobile security baselines for a React Native app, with secure token storage in Keychain/Keystore, no secrets in the JS bundle, deep-link and input validation, a TLS and pinning stance, and logging without PII. Use when storing credentials, handling deep links, adding config or keys, or adding logs. |
| [`react-native-permissions-and-push`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-permissions-and-push.md) | `ai-toolkit-react-native` | Runtime permissions at point of use (denied vs blocked), permission strings via config plugins, push token registration, Android channel, server send with receipts. |
| [`react-native-e2e-tests`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-e2e-tests.md) | `ai-toolkit-react-native` | Write Maestro end-to-end flows for a React Native app with stable test IDs, deterministic test data, and a clear split between what belongs in E2E and in unit tests. |
| [`react-native-static-analysis`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-static-analysis.md) | `ai-toolkit-react-native` | Mechanically enforce style and catch bug classes in a React Native repo with TypeScript strict, ESLint flat config, Prettier, boundary rules, lint-staged and husky, all breaking the build in CI. Use when bootstrapping a repo, changing lint/tsc config, or when a violation appears. |
| [`react-native-unit-tests`](../plugins/ai-toolkit-react-native/skills/react-native-develop/references/react-native-unit-tests.md) | `ai-toolkit-react-native` | Write meaningful Jest + React Native Testing Library unit tests for components, hooks, schemas and mappers, with behaviour-focused queries, MSW for network, fakes over mocks, positive/negative/edge cases and a coverage threshold. |
| [`react-native-ci`](../plugins/ai-toolkit-react-native/skills/react-native-operate/references/react-native-ci.md) | `ai-toolkit-react-native` | Generate the GitHub Actions CI/CD setup for a React Native app, with cached installs, required lint/type/test gates, EAS Build or Fastlane builds, versioning and build numbers, and an OTA update stance. |
| [`react-native-app-config-and-updates`](../plugins/ai-toolkit-react-native/skills/react-native-operate/references/react-native-app-config-and-updates.md) | `ai-toolkit-react-native` | `app.config.ts` variants per EAS profile, fingerprint `runtimeVersion`, EAS Update channels and publish workflow, expo-doctor in CI, feature-flag stance. |
| [`react-native-observability`](../plugins/ai-toolkit-react-native/skills/react-native-operate/references/react-native-observability.md) | `ai-toolkit-react-native` | Wire observability into a React Native app with Sentry crash and performance monitoring, structured logging, analytics behind an interface, PII scrubbing and release health. |

## Extension points (where to plug in your own bindings)

The skills deliberately expose **SPIs and configuration knobs** instead
of hard-coding any environment-specific dependency. You can
add wrappers / starters in your own codebase that fill these in without modifying the
catalogue:

| Extension point | Typical binding in your organization |
| --- | --- |
| Spring Boot parent + plain dependencies | An organization-managed BOM and curated starters |
| Vanilla Jenkins declarative pipeline | A one-line call to a private shared library that runs build / sign / scan / push |
| Plain image registry placeholder | Organization registry + image-pull secret + signed-image policy |
| `ResponseEntityExceptionHandler` base class | An organization-specific advice base that adds trace IDs, request URIs, and standardized error codes |
| `CallerContextResolver` SPI | A resolver that reads the organization's custom authentication token shape |
| `ResourceAuthorizationSource` SPI | A client to the organization's authorization / search service |
| Generic `*Client` template | Pre-wired clients for in-house file storage, search, analytics, etc. |

## Maintainer references

| Resource | Purpose |
| --- | --- |
| [`./BACKEND_GUILD.md`](./BACKEND_GUILD.md) | Curated MUST / SHOULD / MAY adoption matrix + apply-order + task-driven recipes + non-negotiables for code review. |
| [`./REGISTRY.md`](./REGISTRY.md) | Machine-readable index of every skill (counts, templates indicator). |
| [`./AUTHORING.md`](./AUTHORING.md) | SKILL.md authoring contract — frontmatter rules, required sections, placeholder syntax, checklist. |
| [`./validate-skills.sh`](../tools/validate-skills.sh) | CI-friendly linter — fails on missing frontmatter, mismatched folder/`name`, broken template links, missing registry entries. |

Run the validator before opening a PR that touches `plugins/*/skills/`:

```sh
bash tools/validate-skills.sh
```

## Release check (maintainers)

`prepare-for-publish.sh` is the maintainers' pre-release gate. It reads an optional, gitignored `.publication-blocklist`
(one substring per line, `#` for comments) and fails if a listed term appears in tracked content, file names, the git
identity for new commits or git history, and it also checks for junk files, attribution lines, secrets and unreachable
objects. Contributors rely on CI (`.github/workflows/ci.yml`) instead; `tools/validate-skills.sh` also applies the
blocklist to `docs/` and `plugins/` when the file exists.

