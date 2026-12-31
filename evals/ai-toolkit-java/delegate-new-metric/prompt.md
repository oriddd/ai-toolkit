---
description: "the main session delegates to `new-metric` for a matching task in a java project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the new-metric agent: Add a Micrometer timer metric for the POST /api/v1/orders endpoint of this service. Orders are stored through OrderRepository (Spring Data JPA, PostgreSQL); the API is internal and needs no authorization.
