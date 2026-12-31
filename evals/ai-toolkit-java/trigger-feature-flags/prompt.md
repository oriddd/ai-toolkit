---
description: "`feature-flags` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

I want to ship the new recommendation engine in our Spring Boot app switched off, and later enable it for 10% of users without redeploying.
