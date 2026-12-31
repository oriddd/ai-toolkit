---
description: "`python-graceful-shutdown` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Every rolling update of our FastAPI orders service on Kubernetes gives clients 502s and connection resets, and the Kafka consumer worker sometimes reprocesses messages. Set up proper shutdown for both.
