---
description: "`pluggable-architecture` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Our Spring Boot services call Redis directly for caching. We want to swap Redis for Infinispan, or run both, purely by configuration. How should I restructure it?
