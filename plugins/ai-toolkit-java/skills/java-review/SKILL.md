---
name: java-review
description: >
  Java / Spring Boot code review and refactoring — SOLID and clean-code audit of a class, package or PR, the 24
  non-negotiables every diff must satisfy and the order to apply the standards, and step-by-step migrations of
  legacy code (RestTemplate to RestClient, @Value to @ConfigurationProperties). Use when reviewing Java code,
  before opening a PR, when planning which standards apply to a change, or when migrating legacy code.
---

# Java Review

This skill performs a structured, evidence-based review of Java code against
the project conventions. The output is a **report**, not a refactor — the
developer accepts/rejects each finding and applies fixes (optionally via the
other skills).

## Which part to read

- **Reviewing code:** follow the review checklist below, then check the diff against `golden-path` §4.
- **Planning a change, or checking a finished diff:** read `golden-path`.
- **Migrating or refactoring legacy code:** read `refactoring-playbook`.

A topic name in backticks, such as `golden-path` §4, means that section of `references/golden-path.md`. Topics of the
`java-develop` and `java-operate` skills are listed at the end. If those skills are not installed, apply the rule as written here.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

| Read | When |
| --- | --- |
| [`golden-path`](./references/golden-path.md) | When planning a change (which topics, in which order), when validating a finished diff, and when reviewing against the 24 non-negotiables. |
| [`refactoring-playbook`](./references/refactoring-playbook.md) | When migrating legacy code step by step, during a review or before a major version bump. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `java-develop`: `data-privacy`, `exception-handling`, `external-client`, `input-validation`, `messaging`, `permissions`, `persistence`, `rate-limiting`, `resilience-patterns`, `sdk-publishing`, `security-hardening`, `validation-pattern`, `api-design`, `async-api-patterns`, `code-structure`, `domain-modeling`, `feature-flags`, `openapi-first-codegen`, `pattern-selection`, `pluggable-architecture`, `response-layout`, `response-mapper`, `spring-boot-conventions`, `strategy-registry-pattern`, `testable-code-principles`, `adapter-contract-tests`, `component-tests`, `integration-tests`, `static-analysis`, `unit-tests`
- `java-operate`: `cd`, `ci`, `github-actions-ci`, `graceful-shutdown`, `health-indicator`, `local-dev-experience`, `observability`, `request-metrics`, `create-repo`, `project-types`
- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->

## When to run a review

- Before opening a PR (run on the diff).
- When onboarding a legacy class to project conventions.
- During design review of a new package.

## Inputs

- A class, a package, or a list of changed files.
- Optionally: the test class(es) for the code under review.

## Review checklist (run **every** item; report PASS / WARN / FAIL / N/A + evidence)

Full review: read **every** file below, in order — do not skip a category. Load a single file only for a scoped review.

| Sections | Topic | Load when | File |
| --- | --- | --- | --- |
| A, B | SOLID and package structure checks | **every full review** | [`solid-and-packaging.md`](./references/solid-and-packaging.md) |
| C | exceptions, logging, concurrency, conventions | **every full review** | [`conventions.md`](./references/conventions.md) |
| D, E, F | test meaningfulness, testability anti-patterns, quantitative limits | **every full review** | [`tests-antipatterns-thresholds.md`](./references/tests-antipatterns-thresholds.md) |

## Do / Don't

✅ Cite **line numbers / class names** as evidence for every finding.
✅ Reference the canonical pattern by skill name so the developer knows where
to look for the template.
✅ When unsure, mark `WARN` not `FAIL`; ambiguity is the reviewer's problem.
❌ Never edit code in this skill — produce a report; the developer applies
fixes via the dedicated skill.
❌ Never report on issues that the parent BOM, ResponseEntityExceptionHandler, or
the Spring Boot starters already solve.

## Cross-references

- `code-hygiene`, `completion-gate` (from `ai-toolkit-general`, if installed) — the language-neutral hygiene check and
  definition of done that run alongside this review.
