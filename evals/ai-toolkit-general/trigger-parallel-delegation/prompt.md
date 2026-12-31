---
description: "`parallel-delegation` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

I need tests added to 12 independent modules. Split the work across subagents in parallel without them stepping on each other's files.
