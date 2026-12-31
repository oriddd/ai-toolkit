---
description: "the main session delegates to `new-feature` for a matching task in a java project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the new-feature agent: Implement order cancellation end to end in this service: a new endpoint, persisting the cancellation, notifying the payment service over HTTP, validation, tests and docs. Orders are stored through OrderRepository (Spring Data JPA, PostgreSQL); the API is internal and needs no authorization.
