# Migrating from 2.x to 3.0

3.0 replaces 80 skills in 22 plugins with 10 skills in 4 plugins. The content moved without being trimmed: each old skill is now a
**topic**, one file inside a broader skill. Old plugin and skill names no longer exist.

## What to do

1. Uninstall the old plugins. In `/plugin` → **Installed**, remove every `ai-toolkit-*` plugin.
2. Update the marketplace: `claude plugin marketplace update ai-toolkit`.
3. Install your language: `claude plugin install ai-toolkit-java@ai-toolkit` (or `-python`, `-react-native`). This also installs
   `ai-toolkit-general`, and the task agents are included.
4. Update your own files (`CLAUDE.md`, commands, agents, `.claude/settings.json`) that use an old name, using the tables below.

## Plugins

| Old | New |
| --- | --- |
| `ai-toolkit-<lang>-design`, `-build`, `-quality`, `-ops`, `-agents` | `ai-toolkit-<lang>` |
| `ai-toolkit-java-scaffold` | `ai-toolkit-java` |
| `ai-toolkit-workflow`, `ai-toolkit-docs`, `ai-toolkit-quality` | `ai-toolkit-general` |

Agents keep their names under the new plugin: `ai-toolkit-java-agents:code-review` is now `ai-toolkit-java:code-review`, and
`ai-toolkit-docs:update-context` is now `ai-toolkit-general:update-context`.

## Skills

| Old skill | New skill | Read |
| --- | --- | --- |
| `code-hygiene` | `ai-toolkit-general:completion-gate` | `references/code-hygiene.md` |
| `completion-gate` | `ai-toolkit-general:completion-gate` | `SKILL.md` |
| `sonar-quality-gate` | `ai-toolkit-general:completion-gate` | `references/sonar-quality-gate.md` |
| `git-commit-conventions` | `ai-toolkit-general:delivery-workflow` | `references/git-commit-conventions.md` |
| `parallel-delegation` | `ai-toolkit-general:delivery-workflow` | `references/parallel-delegation.md` |
| `pr-description` | `ai-toolkit-general:delivery-workflow` | `references/pr-description.md` |
| `release-versioning` | `ai-toolkit-general:delivery-workflow` | `references/release-versioning.md` |
| `context-maintenance` | `ai-toolkit-general:project-docs` | `references/context-maintenance.md` |
| `documentation-and-adr` | `ai-toolkit-general:project-docs` | `references/documentation-and-adr.md` |
| `uml-diagram` | `ai-toolkit-general:project-docs` | `references/uml-diagram.md` |
| `adapter-contract-tests` | `ai-toolkit-java:java-develop` | `references/adapter-contract-tests.md` |
| `api-design` | `ai-toolkit-java:java-develop` | `references/api-design.md` |
| `async-api-patterns` | `ai-toolkit-java:java-develop` | `references/async-api-patterns.md` |
| `code-structure` | `ai-toolkit-java:java-develop` | `references/code-structure.md` |
| `component-tests` | `ai-toolkit-java:java-develop` | `references/component-tests.md` |
| `data-privacy` | `ai-toolkit-java:java-develop` | `references/data-privacy.md` |
| `domain-modeling` | `ai-toolkit-java:java-develop` | `references/domain-modeling.md` |
| `exception-handling` | `ai-toolkit-java:java-develop` | `references/exception-handling.md` |
| `external-client` | `ai-toolkit-java:java-develop` | `references/external-client.md` |
| `feature-flags` | `ai-toolkit-java:java-develop` | `references/feature-flags.md` |
| `input-validation` | `ai-toolkit-java:java-develop` | `references/input-validation.md` |
| `integration-tests` | `ai-toolkit-java:java-develop` | `references/integration-tests.md` |
| `messaging` | `ai-toolkit-java:java-develop` | `references/messaging.md` |
| `openapi-first-codegen` | `ai-toolkit-java:java-develop` | `references/openapi-first-codegen.md` |
| `pattern-selection` | `ai-toolkit-java:java-develop` | `references/pattern-selection.md` |
| `permissions` | `ai-toolkit-java:java-develop` | `references/permissions.md` |
| `persistence` | `ai-toolkit-java:java-develop` | `references/persistence.md` |
| `pluggable-architecture` | `ai-toolkit-java:java-develop` | `references/pluggable-architecture.md` |
| `rate-limiting` | `ai-toolkit-java:java-develop` | `references/rate-limiting.md` |
| `resilience-patterns` | `ai-toolkit-java:java-develop` | `references/resilience-patterns.md` |
| `response-layout` | `ai-toolkit-java:java-develop` | `references/response-layout.md` |
| `response-mapper` | `ai-toolkit-java:java-develop` | `references/response-mapper.md` |
| `sdk-publishing` | `ai-toolkit-java:java-develop` | `references/sdk-publishing.md` |
| `security-hardening` | `ai-toolkit-java:java-develop` | `references/security-hardening.md` |
| `spring-boot-conventions` | `ai-toolkit-java:java-develop` | `references/spring-boot-conventions.md` |
| `static-analysis` | `ai-toolkit-java:java-develop` | `references/static-analysis.md` |
| `strategy-registry-pattern` | `ai-toolkit-java:java-develop` | `references/strategy-registry-pattern.md` |
| `testable-code-principles` | `ai-toolkit-java:java-develop` | `references/testable-code-principles.md` |
| `unit-tests` | `ai-toolkit-java:java-develop` | `references/unit-tests.md` |
| `validation-pattern` | `ai-toolkit-java:java-develop` | `references/validation-pattern.md` |
| `cd` | `ai-toolkit-java:java-operate` | `references/cd.md` |
| `ci` | `ai-toolkit-java:java-operate` | `references/ci.md` |
| `create-repo` | `ai-toolkit-java:java-operate` | `references/create-repo.md` |
| `github-actions-ci` | `ai-toolkit-java:java-operate` | `references/github-actions-ci.md` |
| `graceful-shutdown` | `ai-toolkit-java:java-operate` | `references/graceful-shutdown.md` |
| `health-indicator` | `ai-toolkit-java:java-operate` | `references/health-indicator.md` |
| `local-dev-experience` | `ai-toolkit-java:java-operate` | `references/local-dev-experience.md` |
| `observability` | `ai-toolkit-java:java-operate` | `references/observability.md` |
| `project-types` | `ai-toolkit-java:java-operate` | `references/project-types.md` |
| `request-metrics` | `ai-toolkit-java:java-operate` | `references/request-metrics.md` |
| `golden-path` | `ai-toolkit-java:java-review` | `references/golden-path.md` |
| `quality-review` | `ai-toolkit-java:java-review` | `SKILL.md` |
| `refactoring-playbook` | `ai-toolkit-java:java-review` | `references/refactoring-playbook.md` |
| `python-code-structure` | `ai-toolkit-python:python-develop` | `references/python-code-structure.md` |
| `python-error-handling` | `ai-toolkit-python:python-develop` | `references/python-error-handling.md` |
| `python-external-client` | `ai-toolkit-python:python-develop` | `references/python-external-client.md` |
| `python-fastapi-conventions` | `ai-toolkit-python:python-develop` | `references/python-fastapi-conventions.md` |
| `python-input-validation` | `ai-toolkit-python:python-develop` | `references/python-input-validation.md` |
| `python-integration-tests` | `ai-toolkit-python:python-develop` | `references/python-integration-tests.md` |
| `python-messaging` | `ai-toolkit-python:python-develop` | `references/python-messaging.md` |
| `python-persistence` | `ai-toolkit-python:python-develop` | `references/python-persistence.md` |
| `python-security` | `ai-toolkit-python:python-develop` | `references/python-security.md` |
| `python-static-analysis` | `ai-toolkit-python:python-develop` | `references/python-static-analysis.md` |
| `python-unit-tests` | `ai-toolkit-python:python-develop` | `references/python-unit-tests.md` |
| `python-cd` | `ai-toolkit-python:python-operate` | `references/python-cd.md` |
| `python-ci` | `ai-toolkit-python:python-operate` | `references/python-ci.md` |
| `python-graceful-shutdown` | `ai-toolkit-python:python-operate` | `references/python-graceful-shutdown.md` |
| `python-observability` | `ai-toolkit-python:python-operate` | `references/python-observability.md` |
| `react-native-code-structure` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-code-structure.md` |
| `react-native-e2e-tests` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-e2e-tests.md` |
| `react-native-error-handling` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-error-handling.md` |
| `react-native-input-validation` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-input-validation.md` |
| `react-native-permissions-and-push` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-permissions-and-push.md` |
| `react-native-security` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-security.md` |
| `react-native-state-and-data` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-state-and-data.md` |
| `react-native-static-analysis` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-static-analysis.md` |
| `react-native-unit-tests` | `ai-toolkit-react-native:react-native-develop` | `references/react-native-unit-tests.md` |
| `react-native-app-config-and-updates` | `ai-toolkit-react-native:react-native-operate` | `references/react-native-app-config-and-updates.md` |
| `react-native-ci` | `ai-toolkit-react-native:react-native-operate` | `references/react-native-ci.md` |
| `react-native-observability` | `ai-toolkit-react-native:react-native-operate` | `references/react-native-observability.md` |
