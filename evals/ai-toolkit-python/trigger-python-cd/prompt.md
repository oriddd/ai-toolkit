---
description: "`python-cd` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

We need to deploy our FastAPI orders service and its Kafka consumer worker to Kubernetes. Write the Helm chart, including how the Alembic migrations run on each release.
