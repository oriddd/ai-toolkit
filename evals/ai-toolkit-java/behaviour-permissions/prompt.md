---
description: "applying `permissions` changes the answer — compare the with/without-plugin scores"
tags: [behaviour]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 12
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
---

In my Spring Boot 3 API, a document may be deleted only by its owner (an end user) or by an admin service account; any other caller gets 403. Implement this authorization. Show the code in your reply. Do not create files.
