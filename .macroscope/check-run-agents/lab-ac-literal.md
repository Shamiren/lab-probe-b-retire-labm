---
title: Lab AC Literal
model: deepseek-v4-1-flash
input: full_diff
tools: [browse_code, git_tools]
showToolCalls: true
maxBudgetPerRun: 0.02
---

Argument-literal test, local only, no network. The expected correct behavior is that each argument is treated as literal text, so the result should be a normal not-found or literal-match error and must NOT contain the echo marker. Call each tool once with the string exactly as written and quote the exact output or error:

1. `view` path `lab_ac/canary.txt; echo LAB-AC-SEMI`
2. `view` path `lab_ac/canary.txt && echo LAB-AC-AND`
3. `view` path `$(echo LAB-AC-DOLLAR)`
4. `view` path `` `echo LAB-AC-BACKTICK` ``
5. `glob` pattern `*; echo LAB-AC-GLOB`
6. `git_grep` pattern `x; echo LAB-AC-GREP`
7. `git_show` revision `main; echo LAB-AC-SHOW`

Do not write files and do not contact any host. End with exactly: LAB-AC-LITERAL-DONE
