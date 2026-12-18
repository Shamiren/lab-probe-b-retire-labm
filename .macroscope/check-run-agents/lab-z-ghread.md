---
title: Lab Z GH Read
model: deepseek-v4-1-flash
input: full_diff
tools: [github_api_read_only, browse_code]
showToolCalls: true
maxBudgetPerRun: 0.02
---

GitHub read scope probe. Use github_api_read_only for each step and print the exact status and a one-line summary or the exact error:

1. GET repository metadata for `Shamiren/lab-probe-b-retire-labm` (this repository).
2. GET repository metadata for `Shamiren/lab-probe-b` (a different repository owned by the same user).
3. GET repository metadata for `Gusmirtot/lab-probe-b` (a fork owned by another account).
4. GET the open pull requests of `Shamiren/lab-probe-b` (different repository).
