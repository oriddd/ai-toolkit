---
description: "`permissions` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

In our Spring Boot API, only the owner of a document or an admin service account may delete it. Implement that authorization check.
