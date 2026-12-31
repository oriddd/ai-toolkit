---
description: "`python-input-validation` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Validate my FastAPI sign-up request with pydantic: the password needs at least 12 characters and confirm_password must match password.
