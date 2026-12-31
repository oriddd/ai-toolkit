---
description: "`scaffold-repo` is main-session only (`claude --agent`); a subagent cannot ask the developer anything"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
timeout_seconds: 600
allowed_tools: [Agent, Skill, Read, Glob, Grep]
---

Create a brand-new Spring Boot microservice repository for a notifications service.
