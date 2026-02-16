# Runbook — Person A (Features, Modeling, Trading)

**To do:** Fill in the steps below.

- **Local setup:** Install Python 3.11, copy `configs/env.example` to `.env`, set Snowflake and service URLs. Install deps: `pip install -e .`
- **Features service:** What to run (e.g. `uvicorn services.features.app:app --port 8001`), where config lives, how to hit `/features` and `/health`.
- **Modeling service:** How to run inference API and training job; where model artifacts live.
- **Trading loop:** How to run one tick (`run_tick`) vs the 1-min loop (`run_loop`); env vars for sim exchange and feature/model URLs; where policy gate and risk config live.
- **Debugging:** Log locations, how to test against sim exchange only, how to run integration test (one tick e2e).
- **Tests:** Commands for unit tests and integration test (e.g. `pytest tests/unit/services/test_*.py`, `pytest tests/integration/`).
