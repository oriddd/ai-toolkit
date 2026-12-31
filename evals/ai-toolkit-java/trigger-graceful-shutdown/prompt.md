---
description: "`graceful-shutdown` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

During Kubernetes rolling updates our Spring Boot pods drop in-flight requests and clients see 502s. Fix the shutdown behaviour.
