import os

BACKOFF_LIMIT = 9
RETRY_LIMIT = 7
RETRY_BACKOFF = 2


def backoff_delay(attempt: int, base: int = RETRY_BACKOFF) -> int:
    return min(base * attempt, BACKOFF_LIMIT)  # candidate 1
