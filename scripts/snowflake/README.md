# Snowflake scripts

**To do:** Implement these scripts; run from repo root with `.env` set.

- **create_tables.py** — Read `contracts/snowflake/tables.sql` and execute DDL in Snowflake (create tables and views). Handle idempotency (IF NOT EXISTS / CREATE OR REPLACE VIEW).
- **backfill_bars.py** — Backfill 1-minute bars for a date range and optional symbol list. Person B: call data provider, normalize, insert into `bars_1m`.
- **backfill_news.py** — Backfill news for a date range. Person B: fetch from news source, normalize, insert into `news_raw`.

See `scripts/README.md` for usage examples once implemented.
