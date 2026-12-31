---
description: "the main session delegates to `python-refactor` for a matching task in a python project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the python-refactor agent: src/orders/api/orders.py has business logic in the router, a module-level URL constant and bare Exceptions. Migrate it to our canonical patterns safely, step by step. The service is internal and needs no authorization; keep orders in the existing in-memory store for now.
