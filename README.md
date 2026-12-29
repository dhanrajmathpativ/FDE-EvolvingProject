# FDE_Training_Group2 · Settlement Desk Copilot (SDC)

This repository is used by Group 2 for the FDE training program. It holds our build of the
evolving project: a copilot that helps Northbridge Securities' (fictional) settlement desk clear
trade breaks faster without adding risk. See `docs/Evolving_Project_Settlement_Desk_Copilot.pdf`.

**Synthetic data only. No secrets in the repo. Small PRs, one per increment, reviewed by someone
in a different role. Disclose AI help in the PR.**

## Team roles (Sprint 1)
| Role | Member |
|------|--------|
| Client Lead | _TBD_ |
| Solution Architect | _TBD_ |
| AI Builder | _TBD_ |
| Platform and DevOps | _TBD_ |
| Trust and Eval | _TBD_ |

## Layout
```
docs/               01-discovery … 07-runbook (one folder per phase)
data/               synthetic data (sample/breaks.json now; the data pack later)
backend/            Python, managed by uv
  src/sdc/
    main.py         FastAPI app factory + `sdc-api` entrypoint
    config.py       Settings from SDC_* env vars / .env
    domain/         Break, TriageResult, Proposal, AuditEvent
    services/desk.py  Break desk + human approval gate (works today)
    api/routes/     health, breaks, proposals (approve/reject/execute), audit
    agent/          LangGraph agent: graph, state, nodes          (Sprint 2 stubs)
    rag/            SOP ingest + cited retrieval                  (Sprint 2 stubs)
    mcp_servers/    trade_lookup, ssi_lookup (read-only)          (Sprint 2 stubs)
    integrations/   settlement_batch.py (18:00 IST batch file)    (Sprint 3 stub)
    guardrails/     Bedrock Guardrails config + tests             (Sprint 3)
    observability/  Langfuse setup                                (Sprint 4)
  tests/            pytest
frontend/           React 19 + TypeScript + Vite: the analyst ops console
evals/              golden_set.jsonl + run_evals.py
infra/              CDK or Terraform (Sprint 4)
.github/workflows/  CI: lint, typecheck, tests, evals, build
```

Stubs raise `NotImplementedError` and name the increment and acceptance criteria they belong to.

## What works today
- `GET /api/breaks?break_type=…&status=…` and `GET /api/breaks/{id}` on 12 synthetic breaks
- `POST /api/breaks/{id}/proposals`, then `POST /api/proposals/{id}/approve | reject | execute`
- The approval gate: execute is refused (409) and audited unless approved by a human who is not
  the proposer; payment-detail changes need two distinct approvers.
- `GET /api/audit`: every action, including rejected and blocked ones
- Ops console showing the break queue with a break-type filter

## Prerequisites
- [uv](https://docs.astral.sh/uv/) (installs Python 3.12 automatically)
- Node.js 20+ and npm

## Getting started
```bash
make install
make dev-backend    # http://127.0.0.1:8000  (API docs at /docs)
make dev-frontend   # http://localhost:5173  (proxies /api to the backend)
```

## Quality
| Task      | Backend                          | Frontend                       |
|-----------|----------------------------------|--------------------------------|
| Lint      | `uv run ruff check .`            | `npm run lint` (oxlint)        |
| Format    | `uv run ruff format .`           |                                |
| Typecheck |                                  | `npm run typecheck`            |
| Test      | `uv run pytest`                  | `npm test` / `npm run test:watch` (Vitest) |
| Evals     | `make evals`                     |                                |

`make check` runs everything.

## Adding things
- **Backend dependency:** `cd backend && uv add <pkg>` (dev-only: `uv add --dev <pkg>`),
  e.g. `uv add boto3 langgraph` when Sprint 2 starts.
- **New API route:** create `backend/src/sdc/api/routes/<name>.py` with a `router = APIRouter()`,
  include it in `api/router.py`, add `backend/tests/test_<name>.py`.
- **Frontend dependency:** `cd frontend && npm install <pkg>`
- **New API call:** add a typed function in `frontend/src/api/client.ts` (types mirror
  `backend/src/sdc/domain/models.py`).
