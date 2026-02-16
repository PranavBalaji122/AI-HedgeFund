# AI HedgeFund — Monorepo

AI-native stocks trading system: research + paper/sim trading. Two main areas: **data ingestion** (Person B) and **features/modeling/trading** (Person A). Simulated exchange for testing.

---

## Directory tree (with brief comments)

```
.
├── configs/                 # Env templates and optional service YAML; copy to .env, never commit secrets
├── contracts/               # Shared schemas: Snowflake DDL (snowflake/) and Pydantic models (models/)
├── docs/                    # Architecture diagram + runbooks (Person A, Person B)
├── infra/                   # Optional IaC and deployment notes; secrets guidance
├── scripts/                 # One-off admin: create Snowflake tables, backfill bars/news, seed portfolio
│   └── snowflake/           # create_tables, backfill_bars, backfill_news (see READMEs)
├── services/
│   ├── ingestion/           # Person B: 1-min bars + news → Snowflake, normalization, quality, latest views
│   ├── features/            # Person A: NLP features, feature builder, FastAPI
│   ├── modeling/            # Person A: training + inference, FastAPI
│   ├── trading_loop/       # Person A: policy gate, portfolio/risk, OMS, post-trade; 1-min job runner
│   └── sim_exchange/       # Simulated exchange: accept orders, return fills (no Snowflake)
├── shared/                  # Shared libs: Snowflake client, logging, config loader
├── tests/                   # Unit tests per service + integration: one-tick e2e
│   ├── unit/                # test_ingestion, test_features, test_modeling, test_trading_loop, test_sim_exchange
│   └── integration/         # One tick end-to-end test
├── .env.example             # Env template at root; copy to .env
├── docker-compose.yml       # Run all services locally
└── pyproject.toml           # Python 3.11, deps, pytest config
```

---

## What each top-level directory does

| Directory    | Purpose |
|-------------|---------|
| **configs/** | Environment variable templates and optional YAML (ingestion, trading_loop). Copy to `.env` at repo root; keep secrets out of repo. |
| **contracts/** | Single source of truth for Snowflake table definitions (`snowflake/tables.sql`) and shared Pydantic models (bars, orders, fills, signals). All services and scripts align to these. |
| **docs/** | Architecture diagram and runbooks: Person A (features, modeling, trading), Person B (ingestion, Snowflake, backfills, quality). |
| **infra/** | Optional infrastructure-as-code and deployment notes; where to store secrets in production. |
| **scripts/** | Admin tasks: create Snowflake tables from DDL, backfill bars/news, seed portfolio. Run from repo root with `.env` set. |
| **services/** | Five runnable components: ingestion (job), features (FastAPI), modeling (FastAPI), trading_loop (1-min job), sim_exchange (FastAPI). Each has its own README and Dockerfile. |
| **shared/** | Common code: Snowflake connection, logging, config. Used by ingestion, features, modeling, trading_loop. |
| **tests/** | Unit tests per service and shared lib; integration test that runs one “tick” end-to-end. See `tests/README.md` for strategy. |

---

## Person A vs Person B — where to work

- **Person B:**  
  **services/ingestion/** (bars + news ingestion, normalization, quality checks, “latest” views).  
  **contracts/snowflake/** (ownership of bars_1m, news_raw, latest_bars, latest_news).  
  **scripts/snowflake/** (create_tables, backfill_bars, backfill_news).  
  **docs/runbook-person-b.md.**

- **Person A:**  
  **services/features/** (NLP, feature builder).  
  **services/modeling/** (training, inference).  
  **services/trading_loop/** (policy gate, portfolio/risk, OMS, post-trade, 1-min loop).  
  **contracts/snowflake/** (trading tables: orders, fills, portfolio_snapshots, features, predictions) and **contracts/models/** (shared DTOs).  
  **configs/trading_loop.example.yaml**, **docs/runbook-person-a.md.**

- **Shared:**  
  **contracts/**, **shared/**, **configs/**, **docs/architecture.md**, **tests/**, **sim_exchange** (used by both for testing).

---

## How to run locally (minimal)

1. **Prereqs:** Docker and Docker Compose (or Python 3.11 + `pip install -e .` to run services by hand).
2. **Secrets:** Copy `configs/env.example` or `.env.example` to `.env` at repo root. Set Snowflake credentials and any service URLs. Do not commit `.env`.
3. **All services with Docker:**
   ```bash
   docker compose up -d
   ```
   - Sim exchange: http://localhost:8000  
   - Features: http://localhost:8001  
   - Modeling: http://localhost:8002  
   - Ingestion and trading_loop are run as jobs; run once with e.g.  
     `docker compose run --rm ingestion python -m services.ingestion.run_once`  
     `docker compose run --rm trading_loop python -m services.trading_loop.run_tick`
4. **One service:** From repo root, set `PYTHONPATH=.` and run the app or job for that service (see each service’s README).
5. **Tests:** See `tests/README.md`. Run unit tests and the one-tick integration test as documented there and in the runbooks.

For full step-by-step instructions, use **docs/runbook-person-a.md** and **docs/runbook-person-b.md**.
