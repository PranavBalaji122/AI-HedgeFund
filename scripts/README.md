# Scripts

One-off admin and ops tasks. Run from repo root with `.env` set (or pass Snowflake credentials).

- **snowflake/create_tables.py** — Create Snowflake tables/views from `contracts/snowflake/tables.sql`.
- **snowflake/backfill_bars.py** — Backfill 1-minute bars for a date range (Person B).
- **snowflake/backfill_news.py** — Backfill news (Person B).
- **trading/seed_portfolio.py** — Initialize portfolio snapshot or seed sim state (Person A).
