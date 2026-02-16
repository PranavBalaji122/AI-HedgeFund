# Trading loop (Person A)

**Owner: Person A.**

Orchestrates the 1-minute tick: policy gate (no-trade), portfolio/risk, OMS/execution gateway, post-trade metrics. Runs as a simple job (every 1 min); rebalance is daily.

- **Policy gate**: no-trade list, risk limits.
- **Portfolio / risk**: current positions, limits, target weights from signals.
- **OMS / execution gateway**: send orders to sim exchange (or live broker adapter).
- **Post-trade**: persist orders/fills and portfolio snapshots to Snowflake.

## Config

- Env: `SNOWFLAKE_*`, `SIM_EXCHANGE_URL`, `FEATURES_SERVICE_URL`, `MODEL_SERVICE_URL`, `LOG_LEVEL`.
- Optional: `configs/trading_loop.example.yaml`.

## Run locally

```bash
# One tick (for testing)
python -m services.trading_loop.run_tick
# Or long-lived loop (every 60s)
python -m services.trading_loop.run_loop
# Docker
docker compose run --rm trading_loop python -m services.trading_loop.run_tick
```

## Tests

`pytest tests/unit/services/test_trading_loop.py` and `tests/integration/test_one_tick_e2e.py`
