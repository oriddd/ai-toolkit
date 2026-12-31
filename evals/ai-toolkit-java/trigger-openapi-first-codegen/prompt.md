---
description: "`openapi-first-codegen` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

We keep our OpenAPI spec in api.yaml. Set up the Spring Boot Maven build to generate the controllers and DTOs from it.
