## ai-toolkit Java / Spring Boot standards (MANDATORY routing)

Standards apply only if LOADED — no code from memory. Load the skill with the Skill tool by its qualified name, then **Read each
topic file** the row lists (`references/<topic>.md` in that skill), before asking clarifying questions.

**`ai-toolkit-java:java-develop`** — any Java code or test

| Task | Topics to read |
| --- | --- |
| Any class, package, service | `code-structure`, `testable-code-principles`, `unit-tests` |
| New layer, client or abstraction | `pattern-selection` |
| New REST endpoint | `api-design`, `permissions`, `exception-handling`, `input-validation`, `component-tests` |
| Runtime-selected behaviour, `?layout=`, response versions | `strategy-registry-pattern`, `response-layout`, `response-mapper` |
| Config, `@Async`, caching; domain model | `spring-boot-conventions`; `domain-modeling` |
| OpenAPI codegen; long-running API; toggle | `openapi-first-codegen`; `async-api-patterns`; `feature-flags` |
| Entity, query, migration; Kafka / RabbitMQ | `persistence`; `messaging` |
| Call an external service | `external-client`, `resilience-patterns` |
| Rate limit; security; personal data | `rate-limiting`; `security-hardening`; `data-privacy` |
| Swap a cache, broker, DB | `pluggable-architecture`, `adapter-contract-tests` |
| Real DB / broker tests; lint | `integration-tests`; `static-analysis` |
| Validation rationale; shared library | `validation-pattern`; `sdk-publishing` |

**`ai-toolkit-java:java-operate`** — new repository (`project-types`, `create-repo`), pipeline (`ci` or `github-actions-ci`, never
both), `cd`, `observability`, `request-metrics`, `health-indicator`, `graceful-shutdown`, `local-dev-experience`

**`ai-toolkit-java:java-review`** — review a diff; plan a change (`golden-path`); migrate legacy code (`refactoring-playbook`)

Agents (`ai-toolkit-java:`): new-endpoint, new-feature, new-validation, new-metric, new-microservice-client, new-kafka-consumer,
refactor, scaffold-repo, test-writer, code-review.

Before saying done, run `ai-toolkit-general:completion-gate` (`mvn -B clean verify` or `./gradlew build`, wrapper first) and check the
diff against `golden-path`. Never commit unless the developer asks. Postman skills: Postman collections only. `CLAUDE.md` overrides
skill defaults.
