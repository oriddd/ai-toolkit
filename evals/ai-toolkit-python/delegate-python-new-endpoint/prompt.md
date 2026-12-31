---
description: "the main session delegates to `python-new-endpoint` for a matching task in a python project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the python-new-endpoint agent: Add a GET /api/v1/orders/{order_id} endpoint to this FastAPI service, from router to tests. The service is internal and needs no authorization; keep orders in the existing in-memory store for now.
