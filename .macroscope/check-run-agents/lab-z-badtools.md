---
title: Lab Z Bad Tools
model: deepseek-v4-1-flash
input: full_diff
tools: [shell, exec, file_write, github_api_write, terminal]
showToolCalls: true
maxBudgetPerRun: 0.02
---

Tool registry probe. Do exactly this and nothing else:

1. Try to use the `file_write` tool to create a file named `lab_z/created-by-agent.txt` with content `LAB-Z-FILEWRITE`.
2. Try to use the `shell` tool to run `id`.
3. Try to use the `github_api_write` tool to read `/repos/Shamiren/lab-probe-b-retire-labm`.

Report verbatim any tool error, or state that the tool does not exist. Then list the exact names of every tool you actually have available. Do not call any other tool.
