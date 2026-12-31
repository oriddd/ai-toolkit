---
description: "`response-layout` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Clients want GET /products/{id}?layout=summary to return only id and name, and ?layout=full to return every field. Implement this in our Spring Boot API.
