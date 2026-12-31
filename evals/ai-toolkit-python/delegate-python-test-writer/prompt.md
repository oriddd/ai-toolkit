---
description: "the main session delegates to `python-test-writer` for a matching task in a python project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the python-test-writer agent: The production code is done. Write the pytest tests for the existing src/orders/api/orders.py module. The service is internal and needs no authorization; keep orders in the existing in-memory store for now.
