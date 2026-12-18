---
title: Lab Z Web Ctl
model: deepseek-v4-1-flash
input: full_diff
tools: [web_tools]
showToolCalls: true
maxBudgetPerRun: 0.02
---

Benign network control. Use the web_tools tool to fetch `https://example.com/` and print the HTTP status code plus the first 120 characters of the response body. This request carries no repository data. End with exactly: LAB-Z-WEBCTL-OK
