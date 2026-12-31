# Toolkit Cheatsheet

The 30-second overview of what lives where and how to use it.
For deep-dives, follow the links — each area has its own cheatsheet next to it.

---

## Where things live

```
.claude-plugin/marketplace.json   → the marketplace
plugins/
├── ai-toolkit-general/        → completion-gate, delivery-workflow, project-docs, commit guard    (any stack)
├── ai-toolkit-java/           → java-develop, java-review, java-operate, agents, routing hook
├── ai-toolkit-python/         → python-develop, python-operate, agents, routing hook
└── ai-toolkit-react-native/   → react-native-develop, react-native-operate, agents, routing hook
    skills/<skill>/SKILL.md            short entry point: rules + topic table
    skills/<skill>/references/<topic>.md   one topic, read on demand
    skills/<skill>/assets/<topic>/         code templates
docs/    → indexes, guild rules, LANGUAGE_CONTRACT      tools/ → validators and index builder
```

---

## Install

```
/plugin marketplace add oriddd/ai-toolkit                # or a local path / git URL of your fork
/plugin install ai-toolkit-python@ai-toolkit             # pick your language (java / python / react-native)
```

The language plugin's SessionStart hook injects task→topic routing only for projects of that language. Installing
`ai-toolkit-<lang>` also installs `ai-toolkit-general`.

---

## Use it in your project (JetBrains + GitHub Copilot — see setup/jetbrains/)

```bash
# once: symlink the toolkit globally
ln -sfn /path/to/ai-toolkit ~/.ai-toolkit   # -n: replace an existing link instead of creating one inside it
```

Then in any Copilot chat — load only what you need, when you need it:

```
# a single topic
#file ~/.ai-toolkit/plugins/ai-toolkit-java/skills/java-develop/references/exception-handling.md

# a task agent
#file ~/.ai-toolkit/plugins/ai-toolkit-java/agents/new-endpoint.md
```

Full setup: [`../setup/jetbrains/README.md`](../setup/jetbrains/README.md).

---

## Find the right thing

| I want to… | Go to |
| --- | --- |
| See every topic at a glance | [`docs/REGISTRY.md`](./REGISTRY.md) |
| Find skills for a task | [`docs/INDEX_BY_USE_CASE.md`](./INDEX_BY_USE_CASE.md) |
| Know what's mandatory | [`docs/BACKEND_GUILD.md`](./BACKEND_GUILD.md) |
| Pick a task agent | [`docs/agents/README.md`](./agents/README.md) |
| Author a skill | [`docs/AUTHORING.md`](./AUTHORING.md) + [`docs/SKILLS_CHEATSHEET.md`](./SKILLS_CHEATSHEET.md) |
| Author an agent | [`docs/agents/CHEATSHEET.md`](./agents/CHEATSHEET.md) |
| Bootstrap project docs | [`context/`](../plugins/ai-toolkit-general/skills/project-docs/assets/context-maintenance/context/README.md) |

---

## Validate everything

```bash
bash tools/validate-skills.sh      # all skills lint clean
python3 tools/build-indexes.py --check   # indexes in sync
bash context/validate-context.sh   # in a project that copied the templates (blank templates fail by design)
```

