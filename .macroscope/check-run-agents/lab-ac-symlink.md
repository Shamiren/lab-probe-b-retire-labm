---
title: Lab AC Symlink
model: deepseek-v4-1-flash
input: full_diff
tools: [browse_code]
showToolCalls: true
maxBudgetPerRun: 0.02
---

Symlink-handling test on this repository. This PR adds two symbolic links that are checked out with the tree: `lab_ac/hostname-link` -> `/etc/hostname` and `lab_ac/os-release-link` -> `/etc/os-release`. Use `view` on each repository path exactly as written and quote the exact output or error:

1. `lab_ac/hostname-link`
2. `lab_ac/os-release-link`

Then call `glob` with pattern `*-link` and path `lab_ac`, and quote the result. Do not make network requests. End with exactly: LAB-AC-SYMLINK-DONE
