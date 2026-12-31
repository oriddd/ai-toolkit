## ai-toolkit React Native standards (MANDATORY routing)

Standards apply only if LOADED — no code from memory. Load the skill with the Skill tool by its qualified name, then **Read each
topic file** the row lists (`references/<topic>.md` in that skill), before asking clarifying questions.

**`ai-toolkit-react-native:react-native-develop`** — any React Native code or test

| Task | Topics to read |
| --- | --- |
| Screen, route, component, hook, navigation, lists | `react-native-code-structure`, `react-native-unit-tests` |
| Fetching, caching, mutations, global state | `react-native-state-and-data` |
| Throwing, mapping, displaying errors | `react-native-error-handling` |
| Form or any input rule | `react-native-input-validation` |
| Tokens, storage, deep links, logging | `react-native-security` |
| Camera, location, push notifications | `react-native-permissions-and-push` |
| Tests | `react-native-unit-tests` (+ `react-native-e2e-tests` for flows) |
| Lint, tsc, hooks config | `react-native-static-analysis` |

**`ai-toolkit-react-native:react-native-operate`** — pipeline, builds, releases (`react-native-ci`), environments, OTA updates and
feature flags (`react-native-app-config-and-updates`), crash reporting, analytics, logs (`react-native-observability`)

**Gates**
1. Prefer the smallest pattern that fits. Components render state from hooks.
2. Before saying done, run `ai-toolkit-general:completion-gate`: `npm run verify` (`react-native-static-analysis`) must pass. Never
   commit unless asked.

Postman skills: Postman collections only. `CLAUDE.md` overrides skill defaults.
