# SKILL Authoring Guide

This document is the single source of truth for **how skills and topics are structured**. The CI validator
(`tools/validate-skills.sh`) enforces the rules below, so a PR that violates them fails the build.

## 1. Skills, topics and directory layout

A **skill** is the entry point for one activity, such as `java-develop`. A **topic** is one pattern inside it, such as `messaging`.
Add a topic, not a skill, unless no existing skill covers the activity: few skills are easy to find and cheap to list.

```
.claude-plugin/marketplace.json     ← Claude Code marketplace
.github/plugin/marketplace.json     ← Copilot marketplace (same plugins)
plugins/ai-toolkit-<general | lang>/
├── .claude-plugin/plugin.json      ← name, description, version, dependencies
├── .github/plugin/plugin.json      ← same name, description and version, plus the skill list
├── skills/<skill>/
│   ├── SKILL.md                    ← short: rules that always apply + generated topic table
│   ├── references/<topic>.md       ← one topic, read on demand
│   ├── references/<topic>/*.md     ← optional deep dives, linked from the topic file with a "load when"
│   └── assets/<topic>/             ← optional code templates
├── agents/<agent>.md
└── hooks/
tools/catalogue.json                ← every topic: skill, group, when to read it, tier, dependencies, review date
```

**Boundary rule:** skills are copied into other marketplaces, so relative links never leave the plugin. Refer to a topic of another
skill by name (`` `exception-handling` ``).

## 2. SKILL.md and the catalogue

`SKILL.md` frontmatter holds only `name` (equal to the folder) and `description`, so the skill is valid in every tool:

- `description` is at most 600 characters, names the language and says when to use the skill (`Use when …` / `Use before …`).
- The body has the rules that must hold even when no topic is read, then the generated topic table between the `AUTO:topics` markers.
  Never edit the table by hand.
- A topic marked `"core": true` in the catalogue is the body of `SKILL.md` itself (`completion-gate`, and `quality-review` in `java-review`).

Each topic has one entry in `tools/catalogue.json`:

| Key | Meaning |
| --- | --- |
| `plugin`, `skill`, `group` | where the topic lives, and its heading in the topic table |
| `core` | true when the topic is the `SKILL.md` body |
| `when` | when to read it — this becomes the row in the topic table, so make it a concrete situation |
| `summary` | what it covers, for `REGISTRY.md` |
| `tier` | must, should, may or foundational |
| `applies_to` | project types |
| `depends_on` | topics it builds on |
| `hitl` | true when it must ask the developer first |
| `version`, `last_reviewed` | contract version (`MAJOR.MINOR`) and the date of the last review (§9) |

Bump the topic's minor version when a rule is added or changed and the major when one is removed or replaced. Installed users receive
changes through the *plugin* version.

## 3. Topic file sections

A topic file has no frontmatter. It should contain, in roughly this order:

1. **Heading**, then one sentence on when to use it.
2. **Layout / shape** — the file or package structure it produces or expects.
3. **Dependencies** — minimal snippet, public coordinates only.
4. **Numbered sections** — `## 1. <Topic>`, `## 2. <Topic>`, … Keep the numbers stable: other files cite `topic` §N.
5. **Do / Don't** — bullets with ✅ / ❌.
6. **Cross-references** — links within the plugin, names in backticks otherwise.

## 3b. Keep files small

- `SKILL.md` and topic files are each limited to **16 KB**; aim for under 12 KB.
- Move long walkthroughs and code samples from a topic file into `references/<topic>/<name>.md`, and list them in the topic file in a
  table with a *load when* column. Do not nest deeper than that.
- Keep section numbers when moving a section, and verify links with `tools/check-links.py`.

## 3c. Agents and tools

An agent without a `tools:` line inherits every tool. That is deliberate for implementers (`new-feature`, `refactor`,
`test-writer`, …): they edit files, run builds and load skills. **Review agents** (`*-review`) are read-only by
construction and must declare `tools:` without `Write`, `Edit` or `NotebookEdit`; `validate-skills.sh` enforces it.
Give any new agent that only reports findings the same treatment.

## 4. Templating syntax

When a topic ships template files under `assets/<topic>/`, the **only**
allowed placeholder syntax is double-curly:

```text
{{basePackage}}            // e.g. com.example.foo
{{basePackagePath}}        // e.g. com/example/foo
{{serviceName}}            // e.g. my-service
```

Forbidden alternatives (flagged by validator §5):

- `<basePackage>` / `<basePackagePath>` — collides with XML
- `__basePackage__` / `__basePackagePath__` — collides with Java
  reserved identifiers

## 5. Authoring checklist

- [ ] The topic has an entry in `tools/catalogue.json` with a concrete `when`.
- [ ] The topic file has no frontmatter and is under 16 KB.
- [ ] Every `` `topic` §N `` citation resolves to a heading (the validator checks this).
- [ ] Template files use only `{{placeholder}}` syntax.
- [ ] The topic is in the plugin's `hooks/routing.md`, `docs/README.md` and `docs/INDEX_BY_USE_CASE.md`.
- [ ] It has a trigger prompt in `tools/eval_cases/triggers.py` (§10).
- [ ] The plugin version is bumped in both `plugin.json` files.
- [ ] `bash tools/validate-skills.sh` passes with zero errors.

## 6. Adding a topic (walkthrough)

```sh
$EDITOR plugins/ai-toolkit-java/skills/java-develop/references/my-topic.md
$EDITOR tools/catalogue.json                       # add the entry (§2)
$EDITOR plugins/ai-toolkit-java/hooks/routing.md   # name the topic in a row
$EDITOR docs/README.md docs/INDEX_BY_USE_CASE.md   # add it to the indexes
$EDITOR tools/eval_cases/triggers.py               # add a realistic prompt (§10)
python3 tools/build-indexes.py                     # topic tables, REGISTRY.md, BACKEND_GUILD.md
python3 tools/build-evals.py
bash tools/validate-skills.sh
```

## 7. Marking a skill experimental / deprecated

Add a banner immediately after the frontmatter:

```markdown
> ⚠️ **Experimental.** Not yet validated on production projects; conventions may change before promotion to stable.
```

```markdown
> 🚨 **Deprecated since 2026-07-01.** Use `<replacement-skill>` instead.
```

Name the replacement in backticks. The validator requires the Experimental banner on every Python and React Native skill and topic and an `Experimental — `
prefix on those plugins' descriptions; the Deprecated banner is advisory.

## 8. Which skill owns a topic

Design, implementation, tests and static analysis go in `<lang>-develop`; pipelines, deployment, runtime and new repositories in
`<lang>-operate`; reviews and migrations in `<lang>-review`; anything language-neutral in `ai-toolkit-general`. See
[`LANGUAGE_CONTRACT.md`](./LANGUAGE_CONTRACT.md).

## 9. Freshness policy

Skills pin real versions (Java 21, Spring Boot 3.5, Python 3.14, library majors), so they go stale. Every topic is
re-reviewed at least every **180 days**; `last_reviewed` records the date of the last review.

| Age of `last_reviewed` | Validator |
| --- | --- |
| ≤ 150 days | OK |
| 151–180 days | warning: due for review |
| > 180 days, or in the future | error: CI fails |

A review means, for each topic:

1. Check every pinned version and API against the upstream release notes (Spring Boot, Spring Framework, JDK, Maven
   plugins, Python / npm packages, GitHub Actions) and the standards it cites (RFCs, OWASP lists).
2. Fix what moved, keeping the skill's rules intact; record a behaviour change in `docs/CHANGELOG.md`.
3. Run the plugin's eval suite (§10) and the repo checks.
4. Set `last_reviewed` to today and bump the plugin version.

Only bump `last_reviewed` after an actual review — never in bulk to silence the validator. A new major version of a
pinned platform (for example Spring Boot 4) triggers a review of every skill that names it, whatever its date.
`FRESHNESS_MAX_DAYS` overrides the window for a local run only.

## 10. Evals

Each plugin with skills has a `claude plugin eval` suite under `evals/<plugin>/` (Claude Code ≥ 2.1.269). The suites
live at the repo root, not inside the plugin, because a case must load the plugin together with its `dependencies`
(`plugins: ["../../../plugins/<plugin>", …]`) and `claude plugin eval` only loads plugins below the directory it runs
against. A suite has four kinds of case:

- **Trigger cases** (`trigger-<topic>`): a realistic task phrased the way a developer would ask, with `tool_used`
  graders asserting that the skill loaded **and that the topic's file was read**. One per topic.
- **Behaviour cases** (`behaviour-<topic>`): the agent applies the skill to a small task; `regex` graders check the
  output for the skill's rules. Under the default with/without ablation the report shows the score with and without
  the plugin — the before/after evidence that the skill changes the agent's output.
- **Negative cases** (`no-trigger-*`): an unrelated request that must not load the plugin's skills.
- **Agent cases** (`delegate-<agent>`): a small project fixture (`fixture.sh`: a Spring Boot, FastAPI or React Native
  skeleton) and a request that names the agent, as documented in `docs/agents/CHEATSHEET.md`. Graders check that the
  main session starts the plugin agent and that the agent itself reads its key topics. `no-delegate-*` cases check that
  no agent starts for an unrelated question and that the main-session-only `scaffold-repo` is never run as a subagent.

```bash
bash tools/run-evals.sh                     # every trigger + negative case, 1 run, no baseline
bash tools/run-evals.sh behaviour           # behaviour cases, 3 runs, with/without-plugin baseline
bash tools/run-evals.sh agents              # agent cases (runs the fixture scripts, grants the Agent tool)
claude plugin eval . --eval-dir evals --case 'trigger-persistence' --runs 1 --ablation none --trust-plugin   # one case
```

The case files are generated: edit the prompts and graders in `tools/eval_cases/` (`triggers.py`, `behaviour.py`,
`agents.py`) and run `python3 tools/build-evals.py`; CI runs it with `--check`. A behaviour grader must check a rule the model does not follow without the skill — if the without-plugin arm passes it too, it measures nothing. Grade what a skill forbids with a third tuple field, `"not_contains"`, and match the usage (`@TimeLimiter\s*\(`), not the bare name, which a correct answer may mention to warn against it. Graders run in a JavaScript regex engine: no inline flags such as `(?m)` (anchor with `(?:^|\n)`), and no `](` in a pattern (the link checker reads it as a Markdown link). Drop a grader the without-plugin arm passes in two of three runs. `tools/validate-skills.sh` fails when a topic has no trigger case, the case does not load the topic's plugin, or an
agent has no agent case. Add
the trigger case in the same PR as the skill. **What the evals do not cover.** The commit guard and the routing hooks are tested by `tools/test-hooks.sh` (about 250 cases), not by evals. `scaffold-repo` is interactive and main-session only, so it has a negative case (never run as a subagent) but no positive one. Behaviour cases grade text answers in the reply, so a grader such as `Deciders:` can pass on a mention; agent cases grade that the agent wrote a file with one skill rule in it, not that every rule was followed. Treat the evals as a regression net, not proof of completeness.

Evals cost API credits, so CI does not run them: run them before a
release and after any change to a skill's `description`, and record the pass rate in `docs/CHANGELOG.md`.

