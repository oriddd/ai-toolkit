---
description: "`resilience-patterns` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Our Spring Boot service hangs whenever the downstream pricing service is slow. Add timeouts, a circuit breaker and a fallback around that call.
