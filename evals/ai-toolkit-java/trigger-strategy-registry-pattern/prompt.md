---
description: "`strategy-registry-pattern` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

My Spring Boot code has a growing if/else on paymentType (CARD, PAYPAL, BANK_TRANSFER) and we add a new type every quarter. Restructure it so a new type never touches the dispatching code.
