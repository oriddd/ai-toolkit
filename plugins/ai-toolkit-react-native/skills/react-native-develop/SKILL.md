---
name: react-native-develop
description: >
  React Native / Expo development and testing standards — feature-based structure, screens and navigation,
  TanStack Query and Zustand state, typed errors, zod forms and validation, token storage and deep-link security,
  permissions and push, Jest and Testing Library unit tests, Maestro end-to-end tests, ESLint and TypeScript. Use
  before designing, writing, changing or explaining ANY React Native code, and when adding or fixing tests, even
  if no production code changes.
---

> ⚠️ **Experimental.** Not yet validated on production projects; conventions may change before promotion to stable.

# React Native Development

Standards for writing React Native (Expo) apps. Tests are part of development, not a later step.

## How to use this skill

1. Find every row below that matches the task and **Read those files before writing code or asking clarifying questions**.
   Do not work from memory: this file is only the summary.
2. A topic name in backticks, such as `react-native-security` §1, means section 1 of `references/react-native-security.md`. A topic file may point to
   deeper files in `references/<topic>/`; read one only when its "load when" applies.

## Rules that always apply

- **Tests ship with the code.** Every new or changed behaviour gets a test in the same change. Read `react-native-unit-tests` for any
  component, hook, schema or service, and `react-native-e2e-tests` for a critical user journey.
- **Smallest pattern that fits;** do not over-engineer.
- **Components render state from hooks:** no fetching or business rules inside them.
- **Group by feature;** other features import only from a feature's `index.ts`.
- **Server data** stays in TanStack Query; never copy it into Zustand.
- **Errors** are `AppError` subclasses; never show a raw server message to the user.
- **Validate** forms, API responses and deep links with zod schemas, never with inline checks.
- **Tokens** go in secure storage, and every value in the JS bundle is treated as public.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

### Design

| Read | When |
| --- | --- |
| [`react-native-code-structure`](./references/react-native-code-structure.md) | Before adding a screen, route, component, hook or feature folder. Data fetching lives in `react-native-state-and-data`. |
| [`react-native-state-and-data`](./references/react-native-state-and-data.md) | When a screen needs remote data, a mutation, a cache, or shared UI/session state. |

### Build

| Read | When |
| --- | --- |
| [`react-native-error-handling`](./references/react-native-error-handling.md) | When throwing, mapping, displaying or reporting any failure. For input rules use `react-native-input-validation`. |
| [`react-native-input-validation`](./references/react-native-input-validation.md) | When adding a form or field rule, or parsing external data (API, deep link, storage). Never ad-hoc if checks in components. |
| [`react-native-permissions-and-push`](./references/react-native-permissions-and-push.md) | When a feature needs camera, location, notifications or push. |
| [`react-native-security`](./references/react-native-security.md) | When storing credentials, handling deep links, adding config or keys, or adding logs. |

### Test and static analysis

| Read | When |
| --- | --- |
| [`react-native-e2e-tests`](./references/react-native-e2e-tests.md) | When a critical user journey needs device-level verification or a flow is flaky. Component and hook logic lives in `react-native-unit-tests`. |
| [`react-native-static-analysis`](./references/react-native-static-analysis.md) | When bootstrapping a repo, changing lint or tsc config, or fixing a violation. |
| [`react-native-unit-tests`](./references/react-native-unit-tests.md) | When a component, hook, schema or service is created or coverage drops. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
- `react-native-operate`: `react-native-app-config-and-updates`, `react-native-ci`, `react-native-observability`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->
