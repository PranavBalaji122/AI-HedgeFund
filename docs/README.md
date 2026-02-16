# Docs

- **architecture.md** — Add a high-level architecture diagram (e.g. Mermaid or image) showing: data ingestion → Snowflake; features + modeling services; trading loop (policy, portfolio, OMS) → sim exchange; orders/fills/portfolio back to Snowflake. Include 1-min tick and daily rebalance.
- **runbook-person-a.md** — Person A runbook: how to run features, modeling, trading_loop locally; how to run one tick and the loop; how to debug policy/portfolio/OMS; where configs live; how to run tests.
- **runbook-person-b.md** — Person B runbook: how to run ingestion; how to create/backfill Snowflake tables; quality checks and “latest” views; how to add new bar/news sources; how to run ingestion tests.

Put the actual diagram and runbook content in those files.
