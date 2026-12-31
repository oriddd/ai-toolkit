---
description: "`documentation-and-adr` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

We decided to move our order events from RabbitMQ to Kafka. Record that decision for the repository as an Architecture Decision Record.
