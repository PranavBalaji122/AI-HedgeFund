# Simulated exchange (testing)

Accepts orders and returns fills for paper/sim trading. Used by the trading_loop OMS to submit orders and receive fill events.

- **POST /orders** — Submit order (symbol, side, quantity, order_type, limit_price).
- **GET /orders** — List open/closed orders.
- **GET /fills** — List fills (or webhook/callback in a richer impl).
- **GET /health** — Health check.

No Snowflake dependency; stateless or with in-memory state for local runs.

## Run locally

```bash
uvicorn services.sim_exchange.app:app --host 0.0.0.0 --port 8000
docker compose up sim_exchange
```

## Tests

`pytest tests/unit/services/test_sim_exchange.py`
