---
description: "the main session delegates to `refactor` for a matching task in a java project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the refactor agent: OrderService in this repo uses @Value fields, a hand-built RestTemplate and raw RuntimeExceptions. Migrate it to our canonical patterns safely, step by step. Orders are stored through OrderRepository (Spring Data JPA, PostgreSQL); the API is internal and needs no authorization.
