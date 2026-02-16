# Modeling service (Person A)

**Owner: Person A.**

- Model training (offline): read features from Snowflake, train, persist model artifact.
- Inference API: given symbol + optional timestamp, return prediction (e.g. return forecast).
- FastAPI: `POST /predict` with `{ "symbol": "AAPL", "ts_utc": "..." }` → `{ "signal": 0.001, "model_version": "v1" }`.

Consumed by the trading loop every minute for signals; policy gate and portfolio logic live in trading_loop.

## Config

- Env: `SNOWFLAKE_*`, `LOG_LEVEL`. Optionally model artifact path or registry URL.

## Run locally

```bash
uvicorn services.modeling.app:app --host 0.0.0.0 --port 8002
docker compose up modeling
```

## Tests

`pytest tests/unit/services/test_modeling.py`
