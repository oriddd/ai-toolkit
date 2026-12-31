---
description: "`code-hygiene` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Clean up my diff before review: remove comments that just restate the code, dead code, and tests that don't test anything meaningful.
