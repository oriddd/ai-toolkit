# Language Contract

There is one plugin per language and one neutral plugin.

| Plugin | Skills |
| --- | --- |
| `ai-toolkit-general` | `completion-gate`, `delivery-workflow`, `project-docs` — any stack |
| `ai-toolkit-<lang>` | `<lang>-develop` (design, build **and test**), `<lang>-operate` (CI/CD, runtime), optionally `<lang>-review`; plus the language's task agents and routing hook |

Testing is part of `<lang>-develop`, because developers write tests while they build. Each skill holds **topics**, one file each
under `references/`. `tools/catalogue.json` lists every topic with its skill, tier, dependencies and review date.

## Definition of done

`completion-gate` is the single definition of done for every language. Each language's `static-analysis` topic
supplies the concrete commands (build, tests, static analysis, coverage) that the gate's command table points to —
when you add a language, add its row there. The language's `ci` topic runs that same sequence verbatim (the validator
checks the canonical Python and React Native sequences are identical wherever they are quoted). Nobody commits until the developer asks; `ai-toolkit-general` backs that with a best-effort hook (a safety net, not a guarantee).

## Topic naming

Java is the original set and keeps unprefixed topic names (`code-structure`). Every other language prefixes its topics with the
language slug (`python-code-structure`, `react-native-code-structure`), so a name identifies exactly one file.

## Agents

Agents follow the topic naming rule: Java unprefixed (`test-writer`), others `<slug>-<agent>`
(`python-test-writer`, `react-native-code-review`). A language plugin provides at least a code-review
agent (read-only, applies `code-hygiene`), a test-writer worker, and one agent per code-writing task shape
(endpoint / screen / feature / refactor). Code-writing agents must carry the commit policy and run
`completion-gate`; `update-context` is the one neutral agent (in `ai-toolkit-general`).

## Required topics for a language

A language is **complete** when it provides `code-structure`, `error-handling` (Java: `exception-handling`), `input-validation`,
`unit-tests`, `static-analysis` and `ci` (names are `<slug>-<topic>`).

Languages marked **experimental** (plugin description starts with `Experimental — `, every skill, topic and agent carries the Experimental banner) may provide only these;
everything else is optional and added as the standards mature.

## Routing hook

The language plugin ships `hooks/hooks.json` (SessionStart) and `hooks/detect-and-route.sh`, which
prints `hooks/routing.md` **only when the project is that language** — at the project root or one workspace level
down (`*/`, `apps/*`, `packages/*`, `services/*`):

| Language | Detect |
| --- | --- |
| Java | `pom.xml`, `build.gradle(.kts)`, `settings.gradle(.kts)`; also an empty project folder (new-service route) |
| Python | `pyproject.toml`, `requirements*.txt`, `setup.py`, `setup.cfg`, `Pipfile` |
| React Native | `package.json` containing `"react-native"` |

`routing.md` is a task → topic table plus 3–4 gates, under 400 words (enforced by the validator).

## Dependencies

`ai-toolkit-<lang>` depends on `ai-toolkit-general`, which depends on nothing. Skills must also work when copied without the other
plugin ([`IMPORTING.md`](./IMPORTING.md)):

- Relative links never leave the plugin. Refer to a topic of another skill by name in backticks.
- Every `SKILL.md` lists the topics it may cite from other skills and says to continue without them when they are missing.
- Hooks and agents are helpers. No skill may need them to work.

## Names, routing and agents at runtime

- Plugin skills and agents are namespaced `plugin:name`. Hooks and agents use the qualified form, followed by the file to read:
  `ai-toolkit-java:java-develop` → `references/code-structure.md`. A bare name can resolve to a stale user-level copy.
- Every routing table stays under 400 words (injected every session) and names only existing skills and topics. Every topic is in
  one. Validated by `tools/validate-skills.sh`.
- Skill descriptions are capped at 600 characters, must contain a `Use when` or `Use before` trigger and must name their language.
- Plugins are cached by `version` — bump it when a plugin's content changes (`tools/check-versions.sh`, enforced in CI).
