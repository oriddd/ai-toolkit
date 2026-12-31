---
name: project-docs
description: >
  Project documentation for any language — README, CONTRIBUTING, architecture docs, Architecture Decision Records
  (ADRs), Mermaid UML and sequence diagrams, and the context/ folder that keeps AI assistants and new team members
  up to date. Use when recording a design decision, drawing a diagram, writing or updating project docs, or after
  a change to features, architecture or project status.
---

# Project Documentation

How projects are documented, in any language.

## How to use this skill

1. Find every row below that matches the task and **Read those files before writing code or asking clarifying questions**.
   Do not work from memory: this file is only the summary.
2. A topic name in backticks, such as `documentation-and-adr` §1, means section 1 of `references/documentation-and-adr.md`. A topic file may point to
   deeper files in `references/<topic>/`; read one only when its "load when" applies.
3. Code templates are in `assets/<topic>/`. Start from them instead of writing the class from scratch.

## Rules that always apply

- **Docs change with the code they describe,** in the same change.
- **A non-trivial design choice gets an ADR.**
- **Diagrams are Mermaid by default,** kept as text next to the docs.
- **Describe what exists.** Mark plans as plans, and do not invent details.

<!-- BEGIN AUTO:topics -->
## Topics — when to read each file

| Read | When |
| --- | --- |
| [`context-maintenance`](./references/context-maintenance.md) | When adding features, changing architecture, or updating project status to keep context up-to-date for AI assistants and team members. |
| [`documentation-and-adr`](./references/documentation-and-adr.md) | When a repo is created or a non-trivial design choice is made. |
| [`uml-diagram`](./references/uml-diagram.md) | When documenting system design, explaining complex flows, or updating architecture documentation. |

## Topics in other skills

These files may cite topics that live in another skill. Load that skill when the task needs them; if it is not installed, continue without it.

- `completion-gate`: `code-hygiene`, `sonar-quality-gate`
- `delivery-workflow`: `git-commit-conventions`, `parallel-delegation`, `pr-description`, `release-versioning`
<!-- END AUTO:topics -->
