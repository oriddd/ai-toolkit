---
name: completion-gate
description: >
  Definition of done for any language — before saying done, prove the build, full tests, static analysis, language
  standards, coverage, code hygiene and the SonarQube quality gate with evidence; never commit until asked. Use
  when finishing any code change, before reporting it done, when reviewing your own diff for needless comments,
  dead code or redundant tests, and when a Sonar gate fails.
---

# Completion Gate Skill
## Topics

Read `code-hygiene` for gate check 7 and `sonar-quality-gate` for check 8.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

| Read | When |
| --- | --- |
| [`code-hygiene`](./references/code-hygiene.md) | When reviewing your own diff before saying done, and before adding a comment, docstring or test. |
| [`sonar-quality-gate`](./references/sonar-quality-gate.md) | When the completion gate reaches Sonar or a pipeline's Sonar gate fails. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->

## When to use

Use at the end of every implementation task, before telling the developer it is done, and again
after each fix the gate makes you do. It decides "done"; the language skills define the details.

## 1. Commit policy — never commit until asked

- Do **not** run `git commit`, `git commit --amend`, `git push`, `git tag` or open a PR unless the
  developer explicitly asks for it in this conversation. Finishing a task is not a request to commit.
- Leave the changes in the working tree. When the gate is green, say so and offer to commit.
- When asked, follow `git-commit-conventions` and commit only the files that belong to the task.
- Do **not** run `git stash`, `git stash pop`, `git checkout -- <file>`, `git restore` or `git clean` mid-task to get a
  clean tree (for a baseline build, for example). It hides or discards the developer's uncommitted work and a failed
  `pop` leaves conflicts. To compare against the base branch, use a separate worktree (`git worktree add`) or ask.
- `ai-toolkit-general` ships a best-effort hook that asks for confirmation before direct `git commit|push|tag|rebase|merge|
  cherry-pick|am|revert|stash`, discards (`git clean`, `git restore`, `git checkout -- <file>`, `git reset --hard`),
  `gh pr create|edit|merge`, and publish or release commands (`npm version|publish`, `uv|poetry|twine publish|upload`,
  `mvn release:*|deploy`, `gradle publish`) in Claude's Bash tool.
  It cannot see aliases, scripts that commit internally, or other tools — it is a backstop, not a guarantee, and a prompt
  does not replace the developer's request. The rule is yours to follow.

Without that hook (Copilot, or a copy of this skill in another plugin) nothing asks for confirmation before `git commit` /
`git push`. Follow §1 yourself.

## 2. The gate

Run in order. On a failure fix the root cause, then restart from the build (a fix can break what already passed).

| # | Check | Passes when |
| --- | --- | --- |
| 1 | **Scope** | `git status` / `git diff --stat` show only files that belong to the task — no debug output, generated noise, formatting churn or stray files — and the size is proportionate to the stated requirements (`code-hygiene` §5). |
| 2 | **Build** | A clean build of the whole project succeeds. |
| 3 | **Tests** | The **full** suite passes, not only the new tests. |
| 4 | **Static analysis** | The language's lint, format and type/analysis checks pass (`static-analysis` skill of the language). |
| 5 | **Standards** | The diff satisfies the language standards: run the language's code-review **agent** through the Agent tool when it is available — `ai-toolkit-java:code-review`, `ai-toolkit-python:python-code-review` or `ai-toolkit-react-native:react-native-code-review` (not the built-in `/code-review` skill) — or apply the language's standards (Java: `java-review` + `golden-path`; Python / React Native: the Do/Don't lists of the loaded `python-*` / `react-native-*` skills) yourself. |
| 6 | **Coverage** | Every new or changed behaviour and branch has a test that would fail if it broke; coverage of the changed code is reported with each uncovered line explained. |
| 7 | **Hygiene** | `code-hygiene` is clean: no needless comments/docs, dead code, speculative abstraction, or redundant tests. |
| 8 | **Sonar** | `sonar-quality-gate` passes on new code, or is reported **not verified** with the reason. Read the CI result; run an analysis yourself only after the developer confirms (it writes to a shared server). |
| 9 | **Docs** | Project docs and context files are updated when the change warrants (`context-maintenance`). `CHANGELOG.md` is edited by hand only when no release bot owns it (`release-versioning`). |

## 3. Commands by language

Prefer the project's own wrapper (`make verify`, `npm run verify`) when it exists.

| Language | Build + tests + analysis | Coverage of changed code |
| --- | --- | --- |
| Java / Maven | `mvn -B clean verify` (Spotless, Checkstyle, SpotBugs, ArchUnit, JaCoCo run in the build) and the project's PIT mutation run, e.g. `mvn org.pitest:pitest-maven:mutationCoverage` (non-negotiable 12, score ≥ 75 %) | `diff-cover target/site/jacoco/jacoco.xml --compare-branch=origin/<default-branch> --src-roots src/main/java`; Sonar new-code coverage |
| Python | the verify sequence from `python-static-analysis` §5: `uv run ruff check . && uv run ruff format --check . && uv run mypy && uv run lint-imports && uv run pytest -m "not integration"` (+ `uv run pytest -m integration` when Docker is available) | `uv run pytest -m "not integration" --cov --cov-report=xml` + `diff-cover coverage.xml --compare-branch=origin/<default-branch>` |
| React Native | `npm run verify` (`tsc --noEmit`, `eslint . --max-warnings 0`, `prettier --check .`, `jest --ci --coverage` — see `react-native-static-analysis`) | `jest --coverage` + changed files from `git diff` |
| Other stack (Go, .NET, Rust, …) | the project's own verify target (`make verify`, `make check`, CI script, `go test ./... && go vet ./...`, `dotnet build && dotnet test`) — read the Makefile / CI config to find it | the stack's coverage tool on changed files; if none is configured, say so |

If a command does not exist for the project, say so — do not invent a substitute and call it passing.
For an other stack no language skill exists: use the project's own verify target, and report every check you could not find a command for (lint, coverage, mutation, Sonar) as **not verified — no command found**, never as pass.

**Blocked by the environment.** When Docker (Testcontainers integration tests) or the PIT run cannot run here —
no Docker daemon, no network, sandbox limits — do not report the build as passing:

- Run what can run and skip only the blocked part explicitly: Java `-DskipITs` for Failsafe integration tests and
  `-DskipPitest` for PIT (`-Dpit.skip` is not a PIT property and does nothing); Python `-m "not integration"`;
  React Native skip the device/emulator E2E run and keep `npm run verify`.
- Report each skipped check as **not verified — blocked by the environment (<reason>)**, never as pass.
- Compare with the baseline where you can: say whether the same check was already blocked or failing before the
  change, so the developer knows what is left to verify in CI.

## 4. Evidence, not assertions

Finish with a table. A row is **pass** only when you saw the command succeed in this session.

One row per gate check, columns Check, Command, Result (Java shown; use the §3 command of your language):

```
| Check           | Command                         | Result                              |
| --------------- | ------------------------------- | ----------------------------------- |
| Scope           | git status --short              | pass — 6 files, all in the task     |
| Build + tests   | mvn -B clean verify             | pass (BUILD SUCCESS, 412 tests)     |
| Static analysis | (part of verify)                | pass                                |
| Standards       | code-review agent               | pass — no findings                  |
| Coverage        | diff-cover jacoco.xml           | pass — 2 uncovered lines: <why>     |
| Hygiene         | code-hygiene §5-6 on git diff   | pass                                |
| Sonar           | read CI gate status             | not verified — no SONAR_TOKEN       |
| Docs            | context-maintenance             | pass — progress-tracker.md updated  |
```

Python: `uv run ruff check . && … && uv run pytest -m "not integration"`, React Native: `npm run verify`.
Results are `pass`, `fail` or `not run/not verified` with the reason. Never write "should pass", and never
turn a skipped check into a pass.

## 5. When a check fails

- Fix the cause in the code. Do **not** make it green by suppressing it: no `@SuppressWarnings`, `# noqa`,
  `eslint-disable`, `@Disabled`/`skip`, deleting or weakening tests, excluding files from coverage or Sonar,
  or lowering thresholds — unless the developer approves that specific suppression, with a stated reason.
- The exclusions the standards themselves prescribe are not suppressions: generated sources are excluded from coverage,
  formatting and static analysis by design (Java non-negotiable 14, `openapi-first-codegen`).
- A flaky or pre-existing failure is reported, not hidden: say which check, which test, and that it predates the change.
- If you cannot make it pass, stop and report what is failing and why instead of declaring done.
- Do not loop: one review and one fix pass per request. When a second round would mostly add code, config or tests around an optional mechanism, report that and propose the smaller design instead (`code-hygiene` §5).

## 6. Delegation

Checks 5–7 are independent reads of the same diff: when subagents are available run them in parallel
(`parallel-delegation`) — the code-review agent is read-only. The build and test runs stay in the main thread
(one build per working tree), and check 8 (Sonar) runs **after** 5–7 because it builds the project itself.

**Run the gate once.** When you are a builder agent that owns the whole task, run the gate yourself (test-writers and other partial-scope agents do not build; the main thread runs the gate for their work, `parallel-delegation` §3) and return the
§4 evidence table with your result. The calling session relays that table verbatim and does not re-run the gate
unless the code changed after the table was produced — then it re-runs from the build. If the Agent tool is not
available to you, apply the check 5 standards inline and say so in the table.

## Anti-patterns

- ❌ Committing "to save progress" or because the task finished.
- ❌ Reporting done after running only the new tests.
- ❌ Calling Sonar green without having reached the server.
- ❌ Green by suppression, exclusion or a lowered threshold.
- ❌ Padding tests to reach a coverage number.
- ❌ `git stash` / `stash pop` mid-task to get a clean tree — use a separate worktree.
- ❌ Reporting a check blocked by the environment (Docker, PIT) as pass.
- ✅ Fix, re-run from the build, report with evidence, then ask whether to commit.

## Cross-references

`git-commit-conventions`, `parallel-delegation` and `release-versioning` are topics of the `delivery-workflow` skill, and
`context-maintenance` of `project-docs`. If those skills are not installed: §1 applies as written; when asked to commit, use
Conventional Commit subjects (`type(scope): imperative summary`, ≤ 72 characters, no trailing period) and one logical change per
commit; report docs as "not verified — docs skill not installed" when the change needs doc updates; run check 5 inline and do not
delegate to review agents.

`code-hygiene`, `sonar-quality-gate`, `parallel-delegation`, `context-maintenance`, `git-commit-conventions` (when asked to
commit), and per language its static-analysis, unit-test and review skills (Java `static-analysis`, `unit-tests`, `java-review`, `golden-path`; `python-static-analysis`, `python-unit-tests`; `react-native-static-analysis`, `react-native-unit-tests`).
