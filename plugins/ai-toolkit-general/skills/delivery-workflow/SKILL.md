---
name: delivery-workflow
description: >
  Delivery workflow for any language — git commits (Conventional Commits, splitting work into small commits), pull
  request descriptions, releases, semantic versioning and changelogs, and handing work to parallel subagents. Use
  when creating or splitting commits, writing or updating a PR description, releasing or versioning, or when a
  task has two or more independent parts to delegate.
---

# Delivery Workflow

How work is committed, described, released and delegated, in any language.

## How to use this skill

1. Find every row below that matches the task and **Read those files before writing code or asking clarifying questions**.
   Do not work from memory: this file is only the summary.
2. A topic name in backticks, such as `git-commit-conventions` §1, means section 1 of `references/git-commit-conventions.md`. A topic file may point to
   deeper files in `references/<topic>/`; read one only when its "load when" applies.

## Rules that always apply

- **Never commit, push or tag until the developer asks.** Finishing a task is not a request to commit.
- **Each commit** has one purpose, builds on its own and uses a Conventional Commit subject.
- **Before editing a PR description,** fetch the current one so nobody's edits are lost.
- **Before dispatching a subagent,** read `parallel-delegation`. Never let two agents edit the same file, and check what comes back.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

| Read | When |
| --- | --- |
| [`git-commit-conventions`](./references/git-commit-conventions.md) | When creating a commit, splitting work into commits, or preparing a branch for review. |
| [`parallel-delegation`](./references/parallel-delegation.md) | When a task spans two or more independent units or before dispatching any subagent; skip for small single-file changes. |
| [`pr-description`](./references/pr-description.md) | When creating a PR, updating its description, or summarising a branch for reviewers. |
| [`release-versioning`](./references/release-versioning.md) | When releasing a service or library or setting up its versioning. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `project-docs`: `context-maintenance`, `documentation-and-adr`, `uml-diagram`
- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
<!-- END AUTO:topics -->
