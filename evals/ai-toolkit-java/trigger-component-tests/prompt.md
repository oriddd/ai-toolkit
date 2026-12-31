---
description: "`component-tests` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Write tests that boot my whole Spring Boot application and call the /orders REST API end to end, with the downstream HTTP clients replaced by fakes.
