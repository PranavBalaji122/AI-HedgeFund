# Ingestion service (Person B)

**Owner: Person B.**

- Ingest 1-minute bars and news into Snowflake.
- Normalize and run quality checks.
- Maintain “latest” views (see `contracts/snowflake`).

Run as a scheduled job (cron/airflow) or one-off. Not a long-lived HTTP server by default; can expose a small FastAPI app for health and manual triggers.

## Config

- Env: `SNOWFLAKE_*`, `LOG_LEVEL`. See `configs/env.example`.
- Optional: `configs/ingestion.example.yaml` for symbols and quality rules.

## Run locally

```bash
# From repo root, with .env set
pip install -e .
python -m services.ingestion.run_once
# Or with Docker
docker compose run --rm ingestion python -m services.ingestion.run_once
```

## Tests

`pytest tests/unit/services/test_ingestion.py`
