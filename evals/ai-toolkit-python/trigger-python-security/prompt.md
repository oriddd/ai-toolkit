---
description: "`python-security` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Protect my FastAPI order endpoints with JWT bearer tokens from our identity provider, and make sure customers can only see their own orders.
