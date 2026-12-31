---
description: "`health-indicator` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Add a readiness check to my Spring Boot service so the pod is not marked ready until the billing API it depends on is reachable.
