---
description: "`adapter-contract-tests` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Our Spring Boot app has a CachePort with a Redis adapter and a new Caffeine adapter. How do I prove both adapters behave identically with one shared test suite?
