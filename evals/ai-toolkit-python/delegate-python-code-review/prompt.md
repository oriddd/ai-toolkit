---
description: "the main session delegates to `python-code-review` for a matching task in a python project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the python-code-review agent: Review my changes to src/orders/api/orders.py against our Python standards before I open the pull request. Do not change anything.
