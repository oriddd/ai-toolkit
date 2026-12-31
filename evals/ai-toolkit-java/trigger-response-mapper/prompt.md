---
description: "`response-mapper` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

We need to serve v1 and v2 of the Customer response from the same Spring Boot endpoint, with the version chosen by the Accept header.
