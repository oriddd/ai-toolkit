## ai-toolkit workflow (MANDATORY, any language)

Standards apply only if LOADED — no code from memory. Load the skill with the Skill tool by its qualified name, then **Read each
topic file** the row lists (`references/<topic>.md` in that skill), before asking clarifying questions.

| Situation | Load, then read |
| --- | --- |
| Finishing any implementation task (before saying it is done) | `ai-toolkit-general:completion-gate`, then `code-hygiene` |
| Sonar / quality gate | `ai-toolkit-general:completion-gate`, then `sonar-quality-gate` |
| Creating a commit or splitting work into commits | `ai-toolkit-general:delivery-workflow`, then `git-commit-conventions` |
| Writing or updating a PR description | `ai-toolkit-general:delivery-workflow`, then `pr-description` |
| Releases, changelog, versioning | `ai-toolkit-general:delivery-workflow`, then `release-versioning` |
| Work spanning 2+ independent units (layers, tests, docs, review) | `ai-toolkit-general:delivery-workflow`, then `parallel-delegation` |
| ADRs, README/CONTRIBUTING; Mermaid diagrams; `context/` upkeep | `ai-toolkit-general:project-docs`, then `documentation-and-adr`; `uml-diagram`; `context-maintenance` |

**Never commit, push or tag until the developer asks.** A best-effort hook asks for confirmation on direct git commands;
it is not a guarantee. When a task is finished run `completion-gate`, report evidence per check, then offer to commit.
Delegate independent units to subagents per `parallel-delegation` and verify what comes back. Subagents cannot ask the
developer: ask HITL questions here, put the answers in the brief, and answer an agent's `NEEDS INPUT:` the same way.
When an agent did the work, relay its completion-gate table verbatim; re-run the gate only if you changed code after it.
