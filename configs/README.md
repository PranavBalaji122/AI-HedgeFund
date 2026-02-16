# Configs

Environment and service configuration templates. Copy and rename to `.env` in the repo root or per service; never commit secrets.

- **env.example** — Full env template (Snowflake, service URLs, log level).
- **ingestion.example.yaml** — Optional ingestion job config (symbols, sources).
- **trading_loop.example.yaml** — Optional loop config (universe, rebalance time, risk limits).
