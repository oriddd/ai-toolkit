---
description: "`local-dev-experience` is read for a typical request (skill description, routing hook and the topic table)"
tags: [trigger]
plugins: ["../../../plugins/ai-toolkit-java", "../../../plugins/ai-toolkit-general"]
max_turns: 8
allowed_tools: [Skill, Read, Glob, Grep]
---

New developers need two days to run our Spring Boot service locally. Set up docker-compose for Postgres and Kafka plus a Makefile so they can start in minutes.
