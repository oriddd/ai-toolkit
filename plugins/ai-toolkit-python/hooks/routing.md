## ai-toolkit Python / FastAPI standards (MANDATORY routing)

Standards apply only if LOADED — no code from memory. Load the skill with the Skill tool by its qualified name, then **Read each
topic file** the row lists (`references/<topic>.md` in that skill), before asking clarifying questions.

**`ai-toolkit-python:python-develop`** — any Python code or test

| Task | Topics to read |
| --- | --- |
| New module, package, service, settings | `python-code-structure`, `python-unit-tests` |
| Endpoint, router, dependency | `python-fastapi-conventions`, `python-error-handling`, `python-input-validation` |
| Outbound HTTP client | `python-external-client`, `python-error-handling` |
| Authentication, authorization, CORS, secrets | `python-security` |
| Publish or consume events | `python-messaging`, `python-persistence` |
| Raising or mapping errors; validation rule | `python-error-handling`; `python-input-validation` |
| Database model, repository, migration | `python-persistence` |
| Tests | `python-unit-tests` (+ `python-integration-tests` for a real DB or broker) |
| Lint, typing, pre-commit | `python-static-analysis` |

**`ai-toolkit-python:python-operate`** — pipeline or Dockerfile (`python-ci`), Helm chart and Kubernetes (`python-cd`), SIGTERM and
workers (`python-graceful-shutdown`), logs, traces and metrics (`python-observability`)

**Gates**
1. Prefer the smallest pattern that fits.
2. Before saying done, run `ai-toolkit-general:completion-gate`. The verify sequence is `python-static-analysis` §5 (pytest exit code 5 =
   none collected = pass). Fix the cause of a failure; never weaken a check.
3. Never commit unless the developer asks.

Postman skills: Postman collections only. `CLAUDE.md` overrides skill defaults.
