---
description: "`input-validation` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

Add rules to my Spring Boot CreateOrderRequest: deliveryDate must be after orderDate, and sku must match our catalogue format ABC-12345.
