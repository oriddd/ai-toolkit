---
description: "`data-privacy` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Our Spring Boot customer service stores email addresses and phone numbers. For GDPR we need those fields encrypted at rest, masked in logs, and a right-to-be-forgotten delete. How should I implement this?
