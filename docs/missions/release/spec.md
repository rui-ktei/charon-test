---
version: 1
primary_repository: charon
merge_order: [charon]
repositories:
  charon:
    remote: https://github.com/rui-ktei/charon-test.git
    checks: []
---
# Plan
## Problem Statement
A failing request is retried with no growing pause between attempts.
## User Stories
1. As an operator, I want plato_live_backoff.py to offer backoff_delay(attempt).
## Assumptions
None.
