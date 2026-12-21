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
1. As an operator, I want backoff.py to offer backoff_delay(attempt) that doubles the pause with each attempt and never exceeds BACKOFF_LIMIT, so retries back off.
## Assumptions
None.
