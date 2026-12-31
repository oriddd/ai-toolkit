---
description: "`external-client` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

My Spring Boot service needs to call the Inventory service's REST API (GET /items/{id} and POST /reservations). Build the integration code for calling it.
