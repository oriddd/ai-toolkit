---
description: "the main session delegates to `react-native-test-writer` for a matching task in a react-native project"
tags: [agent]
plugins: ["../../../plugins/ai-toolkit-react-native", "../../../plugins/ai-toolkit-general"]
max_turns: 40
timeout_seconds: 2400
allowed_tools: [Agent, Skill, Read, Glob, Grep, Write, Edit]
---

Use the react-native-test-writer agent: The production code is done. Write the Jest and React Native Testing Library tests for the existing LoginScreen component. The backend API already exists at https://api.example.com; no authentication changes are needed.
