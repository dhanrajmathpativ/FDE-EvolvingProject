# Backend (`sdc`)

FastAPI service plus the agent, RAG, MCP and integration modules, managed with uv.
See the root README for the layout.

```bash
uv sync             # install deps into .venv
uv run sdc-api      # start server (SDC_DEBUG=true for auto-reload)
uv run pytest       # tests
uv run ruff check . && uv run ruff format .
```

Configuration is read from `SDC_*` environment variables or `.env` (copy `.env.example`).
AWS credentials come from the sandbox role; never put keys in `.env`, code or notebooks.
