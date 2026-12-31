---
description: "`testable-code-principles` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

This Spring Boot service class uses static helper methods and a global singleton, and it's impossible to unit test. Which design principles should I follow to make it testable?
