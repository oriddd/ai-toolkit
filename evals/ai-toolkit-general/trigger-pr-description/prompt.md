---
description: "`pr-description` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Write the pull request description for my branch, which adds retry with exponential backoff to the payment client.
