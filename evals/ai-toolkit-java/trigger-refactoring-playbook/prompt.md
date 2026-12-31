---
description: "`refactoring-playbook` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Migrate our legacy Spring Boot code from RestTemplate to RestClient step by step, without breaking anything along the way.
