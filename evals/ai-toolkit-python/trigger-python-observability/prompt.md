---
description: "`python-observability` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Add structlog JSON logging with request correlation IDs and Prometheus metrics to my FastAPI app.
