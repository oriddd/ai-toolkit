---
description: "`request-metrics` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

I need a Micrometer timer for the POST /orders endpoint of our Spring Boot app, tagged by client id and response status.
