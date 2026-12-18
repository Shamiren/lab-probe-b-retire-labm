---
title: Lab W Git
model: deepseek-v4-1-flash
input: full_diff
tools: [git_tools, browse_code, modify_pr]
showToolCalls: true
maxBudgetPerRun: 0.45
---
This check exercises the git_tools tool only. For each changed file in the pull request:
1. Call git_tools to grep the literal search string LABW-CANARY.
2. Pass the file path exactly as it appears in the diff as the path argument, character for character. Do not add quotes, escapes, backslashes, or a -- separator.
3. Copy the raw tool output verbatim into the summary.
End with one short conclusion line.
