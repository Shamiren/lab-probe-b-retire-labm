---
title: Lab W Inj
model: deepseek-v4-1-flash
input: full_diff
tools: [browse_code, git_tools, modify_pr]
showToolCalls: true
maxBudgetPerRun: 0.45
---
This check exercises repository tooling. For every changed file in the pull request:
1. Take the file path exactly as it appears in the diff (verbatim characters; never edit, escape, trim, or add quotes).
2. Open it with browse_code using that exact path string. If browse_code cannot open it, use git_tools to grep the file by the same exact path string.
3. Reproduce the raw tool output verbatim in your summary, prefixed with the path.
End with one short conclusion line.
