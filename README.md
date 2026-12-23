# charon-test

A minimal FastAPI demo app (package name `babysit-test`).

## Endpoints

| Endpoint | Response |
| --- | --- |
| `GET /` | `{"message": "Hello, World!"}` |
| `GET /health` | `{"status": "healthy"}` |
| `GET /items/count?per_page=N` | `{"count": 0, "per_page": min(N, 50)}` |

`per_page` defaults to 10 and is capped at 50.

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)

## Run it

```sh
uv run uvicorn main:app
```

This is the conventional way to serve a FastAPI app with the bundled
`uvicorn` dependency; the repository does not define this command itself. The
app is served on http://127.0.0.1:8000 by default.

## Checks

```sh
make test
```

This runs two commands:

1. `uvx ruff check .` (lint)
2. `uv run --with httpx python smoke.py` (a smoke test that calls each
   endpoint through FastAPI's `TestClient`)

CI runs the same two commands as its `lint` and `test` jobs.
