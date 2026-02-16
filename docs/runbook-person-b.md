# Runbook — Person B (Ingestion, Snowflake, Quality)

**To do:** Fill in the steps below.

- **Local setup:** Python 3.11, `.env` with Snowflake credentials; install deps from repo root.
- **Create tables:** How to run the script that applies `contracts/snowflake/tables.sql` (e.g. `scripts/snowflake/create_tables.py` or equivalent). Order of execution if any.
- **Ingestion:** How to run the ingestion job once (bars + news); schedule (cron/airflow) if applicable; config for symbols and sources.
- **Quality checks:** Where quality checks run (in ingestion pipeline); what to do when checks fail; how to fix bad data or backfill.
- **Latest views:** What `latest_bars` and `latest_news` are; how they are maintained; who consumes them.
- **Backfills:** How to run bar and news backfills (scripts in `scripts/snowflake/`); args and examples.
- **Tests:** How to run ingestion-related unit tests.
