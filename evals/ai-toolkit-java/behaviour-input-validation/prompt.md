---
description: "applying `input-validation` changes the answer — compare the with/without-plugin scores"
tags: [behaviour]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 12
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
---

In my Spring Boot 3 API, CreateOrderRequest has orderDate, deliveryDate and sku. deliveryDate must be after orderDate, and sku must be a code the injected SkuCatalogue bean recognises. Add these validation rules. Show the code in your reply. Do not create files.
