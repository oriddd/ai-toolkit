# Importing skills into another marketplace

Every skill folder is self-contained: relative links never leave the plugin, and no skill needs the hooks or agents. You can take a
whole skill or a single topic.

## A whole skill

1. Copy `plugins/<plugin>/skills/<skill>/` into your plugin's `skills/` folder, unchanged.
2. Register it in your plugin's manifest and raise your plugin's version.
3. Run your marketplace's own validation.

| Skill | Files | Copy it when you want |
| --- | --- | --- |
| `java-review` | 6 | the Java review checklist, non-negotiables and refactoring guide |
| `java-develop` | 215 | the Java design, implementation and testing standards |
| `java-operate` | 61 | Java CI/CD, observability and new service setup |
| `python-develop` | 26 | the Python design, implementation and testing standards |
| `python-operate` | 9 | Python CI/CD, shutdown and observability |
| `react-native-develop` | 16 | the React Native design, implementation and testing standards |
| `react-native-operate` | 6 | React Native CI, app config, updates and observability |
| `completion-gate` | 3 | the definition of done, code hygiene and Sonar gate |
| `delivery-workflow` | 6 | commit, PR, release and delegation rules |
| `project-docs` | 25 | ADR, diagram and context documentation rules |

## Single topics, into a skill you already have

1. Copy `references/<topic>.md`. If they exist, also copy the folders `references/<topic>/` and `assets/<topic>/`, keeping the same
   relative positions.
2. Add a row to your `SKILL.md` that says when to read the file. The `when` text in `tools/catalogue.json` is a good start.
3. Check the topic's links: a link to another topic you did not copy must become plain text.

## Before you merge

- **Conflicting rules.** Compare the toolkit's rules with your existing standard and keep one answer per question. Two loaded skills
  that disagree give unpredictable results. Rules that often differ from existing Java standards:
  - no static methods or `*Util` classes (`testable-code-principles`);
  - checked domain exceptions (`exception-handling`);
  - a pass-through `Operation` between controller and service (`code-structure`);
  - no comments that restate code (`code-hygiene`).
- **Overlapping triggers.** If you already have a skill for the same activity, such as a general Java skill, merge into it or make the
  two descriptions clearly different. Otherwise both load for every task.
- **Names in backticks.** Topics cite each other by name. Each `SKILL.md` ends with the topics it may cite from other skills, and says
  to continue without them if they are not installed.
- **Optional helpers.** Agents (`agents/`) and routing hooks (`hooks/`) use names such as `ai-toolkit-java:java-develop`. Change the
  plugin name if you copy them.
