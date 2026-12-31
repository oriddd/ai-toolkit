---
description: "`messaging` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

My Spring Boot order service must consume OrderPlaced events from Kafka without processing duplicates, and messages that keep failing should go to a dead-letter topic.
