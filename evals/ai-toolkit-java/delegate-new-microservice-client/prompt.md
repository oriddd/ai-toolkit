---
description: "the main session delegates to `new-microservice-client` for a matching task in a java project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the new-microservice-client agent: Integrate the Inventory service's REST API (GET /items/{id}) into this service as a new downstream client. Orders are stored through OrderRepository (Spring Data JPA, PostgreSQL); the API is internal and needs no authorization.
