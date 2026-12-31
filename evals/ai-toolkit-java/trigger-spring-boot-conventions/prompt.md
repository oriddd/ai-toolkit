---
description: "`spring-boot-conventions` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

My Spring Boot service reads a dozen payment.* settings with @Value annotations scattered across classes. What's the right way to bind this configuration?
