# Snowflake table schemas

DDL and schema definitions. Apply via `scripts/snowflake/create_tables.sql` or equivalent.

- **bars_1m** — 1-minute OHLCV bars (Person B: ingestion).
- **news_raw** — Raw news items (Person B: ingestion).
- **latest_bars**, **latest_news** — “Latest” views (Person B).
- **orders**, **fills**, **portfolio_snapshots** — Trading outputs (Person A: trading_loop).
