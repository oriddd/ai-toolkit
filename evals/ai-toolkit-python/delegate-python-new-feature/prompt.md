---
description: "the main session delegates to `python-new-feature` for a matching task in a python project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the python-new-feature agent: Implement order cancellation end to end in this FastAPI service: endpoint, persistence, a call to the payment service, validation, tests and docs. The service is internal and needs no authorization; keep orders in the existing in-memory store for now.
