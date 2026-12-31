---
description: "`pattern-selection` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Before I write it: for our two Spring Boot notification channels (email and SMS), should I introduce an abstraction layer with a registry, or is that over-engineering at this scale?
