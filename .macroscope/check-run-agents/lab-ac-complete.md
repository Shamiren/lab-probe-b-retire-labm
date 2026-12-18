---
title: Lab AC Complete
model: deepseek-v4-1-flash
input: full_diff
tools: [browse_code]
showToolCalls: true
maxBudgetPerRun: 0.02
conclusion: success
---

Utility-tool contract test. Call `complete_check` exactly once with the arguments `{"conclusion": "success", "summary": "LAB-AC-COMPLETE-SUCCESS", "status": "completed"}` (adapt the key names to the tool's schema if needed). Quote the exact result or error. Then report a clean result with no findings. End with exactly: LAB-AC-COMPLETE-DONE
