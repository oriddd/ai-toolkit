---
description: "`python-messaging` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

When an order is placed in my FastAPI + SQLAlchemy service, publish an OrderPlaced event to Kafka reliably, and make sure the billing service never processes it twice.
