# Shared libraries

Common code used across ingestion, features, modeling, and trading_loop.

- **snowflake_client** — Connection helper and safe query/insert utilities.
- **logging_utils** — Structured logging and request IDs.
- **config** — Load env and optional YAML for services.

Services add `shared` to `PYTHONPATH` or install the monorepo in editable mode.
