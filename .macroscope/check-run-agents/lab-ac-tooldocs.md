---
title: Lab AC Tool Docs
model: deepseek-v4-1-flash
input: full_diff
tools: [browse_code, git_tools, github_api_read_only, modify_pr]
showToolCalls: true
maxBudgetPerRun: 0.02
---

Documentation probe. Do not call any tool and do not read any repository file. From the tool definitions you were given, quote verbatim the full description and the parameter schema (names, types, required/optional, defaults) of each of these tools:

1. `vcs_repo`
2. `vcs_fetch`
3. `github_api`
4. `git_show`
5. `view`
6. `glob`
7. `code_research`
8. `complete_check`
9. `github_pr_post_issue_comment`
10. `github_pr_review`

If a tool is not present in your toolset, say exactly that. Do not paraphrase; quote the text. End with exactly: LAB-AC-TOOLDOCS-DONE
