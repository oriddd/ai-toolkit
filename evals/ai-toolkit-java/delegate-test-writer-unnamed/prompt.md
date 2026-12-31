---
description: "the main session picks `test-writer` for a matching task without being told its name"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

The production code is done. Write JUnit tests for OrderService and for OrderController — they are independent, so do them in parallel. OrderService also POSTs to the payment service through a RestTemplate it creates itself; do not change production code — write characterisation tests through the HTTP API with the payment service stubbed. The API is internal and needs no authorization.
