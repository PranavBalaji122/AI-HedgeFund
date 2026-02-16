"""Execute one trading tick: get signals, policy gate, portfolio, send orders to sim exchange, log to Snowflake."""
import logging
import os
from datetime import datetime, timezone

import httpx
from shared.config import get_env
from shared.logging_utils import configure_logging

configure_logging("trading_loop")
logger = logging.getLogger("trading_loop")


def run_one_tick() -> None:
    """One tick: predict -> policy gate -> target weights -> OMS -> log orders/fills."""
    logger.info("Tick started")
    base = get_env("SIM_EXCHANGE_URL", "http://localhost:8000")
    model_url = get_env("MODEL_SERVICE_URL", "http://localhost:8002")
    # Placeholder: call model for each symbol, apply policy gate, compute orders, send to sim exchange
    with httpx.Client() as client:
        r = client.get(f"{base}/health", timeout=5.0)
        logger.info("Sim exchange health: %s", r.json())
    # In production: get predictions, check no-trade list, compute orders, submit, persist to Snowflake
    logger.info("Tick finished")


if __name__ == "__main__":
    run_one_tick()
