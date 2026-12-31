---
description: "`python-external-client` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-python", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

My FastAPI service needs to call the billing team's REST API to get a customer's credit limit. Add the client with proper timeouts and retries.
