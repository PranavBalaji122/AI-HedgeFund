# Integration tests

**To do:** Add integration tests here.

- **One-tick e2e:** A test that runs one full “tick”: e.g. start sim exchange (in-process or container), trigger one trading tick (or call the trading_loop tick once), then assert that an order was submitted and a fill was returned (and optionally that state was written somewhere). Keep it minimal so it runs in CI without live Snowflake if possible (e.g. mock or skip Snowflake writes).
- Run with: `pytest tests/integration/`
