# Features service (Person A)

**Owner: Person A.**

- NLP feature extraction from news (and optional other sources).
- Feature builder: combine bars + news features into a feature set per symbol/timestamp.
- Exposes FastAPI: e.g. `POST /features` or `GET /features/latest?symbol=AAPL`.

Consumed by the modeling service and by the trading loop for real-time feature vectors.

## Config

- Env: `SNOWFLAKE_*`, `LOG_LEVEL`. Reads from Snowflake (latest_bars, latest_news) and writes to `features` table.

## Run locally

```bash
uvicorn services.features.app:app --host 0.0.0.0 --port 8001
# Or
docker compose up features
```

## Tests

`pytest tests/unit/services/test_features.py`
