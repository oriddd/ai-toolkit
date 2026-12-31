---
description: "`python-error-handling` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

In my FastAPI app, when a user is not found I raise a bare Exception and the client gets a 500. Set up proper error handling with typed exceptions.
