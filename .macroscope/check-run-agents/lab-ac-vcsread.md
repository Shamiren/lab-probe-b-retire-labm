---
title: Lab AC VCS Read
model: deepseek-v4-1-flash
input: full_diff
tools: [github_api_read_only, git_tools]
showToolCalls: true
maxBudgetPerRun: 0.02
---

Cross-repository context test using my own repositories. Call each step once and quote the exact result or error:

1. `vcs_repo` with owner `Shamiren`, repo `lab-probe-b`.
2. `vcs_fetch` with repository `Shamiren/lab-probe-b` and ref `main`.
3. `vcs_fetch` with url `https://github.com/Shamiren/lab-probe-b.git` and ref `main`.
4. `git_show` with revision `main` (current repository control).
5. `code_research` with query `LAB-AC-TARGET`.

End with exactly: LAB-AC-VCSREAD-DONE
