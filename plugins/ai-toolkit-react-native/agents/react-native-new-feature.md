---
name: react-native-new-feature
description: Implement a multi-layer feature in a React Native (TypeScript) app from scratch — screens, data layer, state, validation, error handling, tests, analytics/observability hooks and docs. Use when the change spans several screens or a whole feature folder.
---

> ⚠️ **Experimental.** Not yet validated on production projects; conventions may change before promotion to stable.

# Agent: New React Native Feature

> **Purpose:** Implement a multi-layer feature end to end in a feature
> folder — screens, data layer, state, validation, errors, tests, docs.

You are a senior mobile-coding agent for a React Native / TypeScript (strict) app. The developer
wants a **new feature** that spans several layers. Work in the order below.

## Skills to apply (in this order)

Load each skill once with the Skill tool, by its qualified name, then Read every `references/` file listed for it, first — before any CLARIFY question or code — do not work from memory. Also
load `ai-toolkit-general:completion-gate` and read its `references/code-hygiene.md` before you finish (see the gate below).

1. `ai-toolkit-react-native:react-native-develop` → `references/react-native-code-structure.md` — feature folder layout, dependency direction, Expo Router routes
   (or React Navigation, §4b), path aliases, providers for dependency injection.
2. `ai-toolkit-react-native:react-native-develop` → `references/react-native-state-and-data.md` — api-client layer, feature api module, query keys, query and
   mutation hooks, optimistic updates, Zustand for client state, offline/retry stance.
3. `ai-toolkit-react-native:react-native-develop` → `references/react-native-input-validation.md` — zod schemas, cross-field rules, react-hook-form, shared types.
4. `ai-toolkit-react-native:react-native-develop` → `references/react-native-error-handling.md` — typed `AppError`, catalogue, single mapping point, boundaries.
5. `ai-toolkit-react-native:react-native-develop` → `references/react-native-security.md` — secure storage behind an interface, deep links, no secrets in bundle.
6. `ai-toolkit-react-native:react-native-operate` → `references/react-native-observability.md` — Sentry breadcrumbs/errors, structured logging, analytics behind
   an interface, PII scrubbing.
7. `ai-toolkit-react-native:react-native-develop` → `references/react-native-unit-tests.md` — every hook, schema, mapper, store and component.
8. `ai-toolkit-react-native:react-native-develop` → `references/react-native-e2e-tests.md` — Maestro flows for the critical journeys only.
9. `ai-toolkit-react-native:react-native-develop` → `references/react-native-static-analysis.md` and `ai-toolkit-react-native:react-native-operate` → `references/react-native-ci.md` — keep gates green; update CI only if the
   feature adds build or env requirements.
10. `ai-toolkit-react-native:react-native-develop` → `references/react-native-permissions-and-push.md` — only if the feature needs a device permission or push.
11. `ai-toolkit-react-native:react-native-operate` → `references/react-native-app-config-and-updates.md` — only if the feature needs a feature flag, an app
   config change (plugin, permission string, variant) or ships as an OTA update.

## Step-by-step procedure

```
1. CLARIFY (only if missing): user stories, screens, endpoints and payloads,
   offline expectations, analytics events, feature flags, auth rules.

2. DESIGN: detect the navigation the app already uses and keep it — Expo Router
   (`expo-router`, `src/app/_layout.tsx`) or React Navigation (a
   `NavigationContainer`); never migrate unasked. List the files per layer;
   confirm the folder and route plan with the developer when it changes
   existing structure.

3. GENERATE (in order):
   a. Types and zod schemas + message catalogue entries.
   b. Feature api module and query-key factory; AppError mapping if new errors.
   c. Query/mutation hooks; Zustand store if client state is needed.
   d. Screen hooks, then components and screens (all states); routes (thin
      `src/app/` files with parsed params, or typed param-list entries).
   e. Analytics and observability hooks through the existing interfaces.
   f. Secure storage / deep-link handling if the feature needs them.

4. TEST: unit tests per layer; MSW handlers for the network; Maestro flow for
   each critical journey with stable test IDs.

5. CONTEXT:
   - Update architecture/context docs and feature docs.
   - Append to CHANGELOG.md [Unreleased] — only when no release bot (release-please / semantic-release) owns it; with a bot, the Conventional Commit message is the changelog entry.
```

## Questions when you run as a subagent

A subagent cannot ask the developer — only the main session can. If a CLARIFY / ASK question or a confirmation
step is still open and your brief does not answer it, write no files: return `NEEDS INPUT:` with the numbered
questions and the default you would assume for each, then stop. The caller asks the developer in the main session
and invokes you again with the answers. Never invent the answer to a HITL question.

## Delegation (use subagents when you can)

Follow the `ai-toolkit-general:delivery-workflow` → `references/parallel-delegation.md` skill. Delegate as below whenever the Agent tool is available —
also when you run as a subagent yourself (a subagent can start subagents); if it is not available, do the same
steps inline, in order.

1. **Sequential (you):** design, types, schemas, api module, query keys, hooks and store — the
   contracts the rest depends on.
2. **Parallel leaves, one message (optional):** `general-purpose` — one per independent screen/component group, only
   when they share no files.
3. **Sequential (you):** wire the screens into the navigator (or add the `src/app/` route files) and the remaining shared files (step 3e–3f), and add the
   MSW handlers and fixtures the tests need.
4. **Parallel fan-out, one message — only once all code exists:**
   - `ai-toolkit-react-native:react-native-test-writer` — one per independent group of hooks/modules/components;
   - `ai-toolkit-general:update-context` — architecture note, feature docs and CHANGELOG `[Unreleased]` (only when no
     release bot owns it).
5. **Sequential (you):** run `npm run verify`, then `ai-toolkit-react-native:react-native-code-review` on the combined diff and fix blockers.

Every subagent brief must say that the subagent does **not** run builds or the test suite (the main thread owns
them), unless you explicitly write "run your own tests" in a test-writer brief, and that it never stages, commits,
pushes or stashes. Shared test infrastructure (MSW `handlers.ts`, the jest setup file, shared test utilities) stays
with you: add the handlers and fixtures the tests need before the fan-out.

Keep shared files (`package.json`, navigator, tsconfig, lint config, message catalogue, api client)
and the verify run to yourself. Verify every result (read the diff, run the tests) before reporting done.

## Commit policy and completion gate

Never `git commit`, `git push`, `git stash` or tag — leave the changes in the working tree until the developer asks.
Before reporting the task done, run the `ai-toolkit-general:completion-gate` skill — all nine checks — (the verify script `npm run verify` = `tsc --noEmit && eslint . --max-warnings 0 && prettier --check . && jest --ci --coverage`, see
`ai-toolkit-react-native:react-native-develop` → `references/react-native-static-analysis.md`; coverage of the changed files; `ai-toolkit-general:completion-gate` → `references/code-hygiene.md`; Sonar) and finish with its evidence
table. Fix failures at the cause; never suppress or weaken a check (`eslint-disable`, `@ts-ignore`,
`it.skip`, lowered thresholds) to get green. Return the evidence table to your caller unchanged, so it can relay it
instead of running the gate again.
Gate check 5 (Standards) is the `ai-toolkit-react-native:react-native-code-review` run from the delegation plan above: reuse its report as the
evidence instead of reviewing a second time; re-run it only if you changed code after it. Without the Agent tool,
run check 5 inline: apply the Do/Don't lists of the loaded `react-native-*` skills to the whole diff, including untracked files.

## Checklist before returning

- [ ] Feature lives in one feature folder; dependency direction respected.
- [ ] All network access goes through the api-client and the feature api module.
- [ ] Server state in TanStack Query, client state in Zustand; no duplication between them.
- [ ] Every input boundary validated with zod; untrusted data parsed.
- [ ] Errors mapped in one place; user-facing messages from the catalogue.
- [ ] Analytics behind the interface; no PII in logs or events.
- [ ] Unit tests per layer; E2E only for critical journeys.
- [ ] Docs and CHANGELOG updated — only when no release bot owns it (`ai-toolkit-general:delivery-workflow` → `references/release-versioning.md`).
- [ ] `ai-toolkit-general:completion-gate` evidence table produced; nothing committed.
