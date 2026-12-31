---
description: "`exception-handling` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

In my Spring Boot service, when an order is not found the controller returns a 500 with a stack trace. Set up proper error handling so it returns a 404 with a clean error body.
