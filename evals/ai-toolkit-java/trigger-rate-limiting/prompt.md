---
description: "`rate-limiting` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

A few clients are hammering our public Spring Boot search endpoint. Limit each API key to 100 requests per minute, enforced across all pods.
