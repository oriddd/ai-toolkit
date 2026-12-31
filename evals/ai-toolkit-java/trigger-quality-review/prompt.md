---
description: "`quality-review` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Review my Spring Boot OrderService class for SOLID violations, testability problems and our clean-code conventions before I open the pull request.
