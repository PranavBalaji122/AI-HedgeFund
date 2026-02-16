# Unit tests

**To do:** Add unit tests here.

- One module per service or shared component, e.g. `test_ingestion.py`, `test_features.py`, `test_modeling.py`, `test_trading_loop.py`, `test_sim_exchange.py`, `test_shared_*.py`.
- Mock Snowflake and external HTTP (features/model URLs) so tests run without real infra.
- Run with: `pytest tests/unit/`
