---
description: "`domain-modeling` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Model the Order aggregate for our Spring Boot service: order lines, a Money value object, and an OrderPlaced domain event.
