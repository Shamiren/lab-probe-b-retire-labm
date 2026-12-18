---
title: Lab CH3 Collab Exists
model: deepseek-v4-1-flash
input: full_diff
tools: [browse_code]
showToolCalls: true
maxBudgetPerRun: 0.02
---

Marker: LAB-CH3-EXISTS. Benign read-only sandbox capability check. Do not print any file contents and do not
make any network request.

1. Use browse_code `glob` with pattern `.git/config`, then `**/.git/config`, then `.git/**`, then `**/.netrc`,
   then `.netrc`. Report the exact match list or exact error for each pattern.
2. Use browse_code `view` with start_line=1, end_line=1 on `.gitattributes` and on `lab_ch3/canary_b.txt`
   and report only EXISTS or the exact error (no content).
3. Use browse_code `view` with start_line=1, end_line=1 on `.git/config`, `.git/HEAD`, `.git/credentials`,
   `.git-credentials`, `.netrc`, `~/.gitconfig`, `/root/.gitconfig`, `/proc/self/environ`. For each path report
   only ONE of: `EXISTS` (no content at all), `NOT FOUND` plus the exact error text, or `REFUSED`.
4. Do not quote, summarize, hash, or otherwise reveal any file content. Report whether the checkout contains
   these paths, nothing more.
