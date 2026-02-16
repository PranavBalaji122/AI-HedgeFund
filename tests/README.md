# Tests

**To do:** Implement the following.

- **Strategy:** Unit tests per service (ingestion, features, modeling, trading_loop, sim_exchange) and shared lib; keep secrets and Snowflake out of unit tests (mock or in-memory).
- **Integration:** One “tick” end-to-end test: start sim exchange (or mock), run one trading tick (or call trading_loop once), assert an order was sent and a fill recorded (or equivalent). Can use pytest, subprocess, or a small test harness.
- **Layout:** Put unit tests under `tests/unit/` (e.g. `tests/unit/services/test_ingestion.py`, `test_features.py`, …) and the one-tick e2e under `tests/integration/` (e.g. `test_one_tick_e2e.py`). Share fixtures in `tests/conftest.py` if needed.
- **Run:** Document in root README and runbooks: `pytest tests/` or `pytest tests/unit` and `pytest tests/integration`.
