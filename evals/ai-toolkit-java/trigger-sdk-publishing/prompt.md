---
description: "`sdk-publishing` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

I want to extract the audit-logging code that three of our Spring Boot services copy into a reusable Spring Boot starter that other teams add as a Maven dependency.
