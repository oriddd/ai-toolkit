---
description: "the main session delegates to `code-review` for a matching task in a java project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the code-review agent: Review my changes to OrderController.java and OrderService.java against our Java standards before I open the pull request. Do not change anything.
