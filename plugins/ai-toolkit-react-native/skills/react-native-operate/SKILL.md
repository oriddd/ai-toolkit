---
name: react-native-operate
description: >
  React Native / Expo delivery and operations — GitHub Actions CI, EAS Build or Fastlane, app versioning,
  app.config environments, over-the-air updates, Sentry crash reporting, analytics and logging. Use when building,
  releasing, updating or monitoring a React Native app, or changing its pipeline or app.config.
---

> ⚠️ **Experimental.** Not yet validated on production projects; conventions may change before promotion to stable.

# React Native Operations

Standards for building, releasing and monitoring React Native (Expo) apps.

## How to use this skill

1. Find every row below that matches the task and **Read those files before writing code or asking clarifying questions**.
   Do not work from memory: this file is only the summary.
2. A topic name in backticks, such as `react-native-ci` §1, means section 1 of `references/react-native-ci.md`. A topic file may point to
   deeper files in `references/<topic>/`; read one only when its "load when" applies.

## Rules that always apply

- **CI runs the same `npm run verify` as local development** (`react-native-ci`).
- **Over-the-air updates** go only to builds with a matching runtime version.
- **Crash reports, analytics and logs** never contain personal data.
- **No secrets in the JS bundle or app config.**

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

| Read | When |
| --- | --- |
| [`react-native-app-config-and-updates`](./references/react-native-app-config-and-updates.md) | When adding an environment, changing app.config, or shipping an OTA update. |
| [`react-native-ci`](./references/react-native-ci.md) | When bootstrapping a pipeline, adding a release path, or changing build or versioning. |
| [`react-native-observability`](./references/react-native-observability.md) | When adding crash reporting, events, logging or tracing, or when production issues cannot be diagnosed. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
- `react-native-develop`: `react-native-error-handling`, `react-native-input-validation`, `react-native-permissions-and-push`, `react-native-security`, `react-native-code-structure`, `react-native-state-and-data`, `react-native-e2e-tests`, `react-native-static-analysis`, `react-native-unit-tests`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->
