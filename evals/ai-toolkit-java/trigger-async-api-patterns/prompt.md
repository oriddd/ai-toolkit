---
description: "`async-api-patterns` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Our Spring Boot report-generation endpoint takes up to three minutes and clients time out. How should the API handle this long-running operation?
