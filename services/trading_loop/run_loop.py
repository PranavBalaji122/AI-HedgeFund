"""Long-lived job: run run_tick every N seconds (e.g. 60)."""
import logging
import time

from shared.config import get_env_int
from shared.logging_utils import configure_logging

from services.trading_loop.run_tick import run_one_tick

configure_logging("trading_loop")
logger = logging.getLogger("trading_loop")

INTERVAL_SEC = get_env_int("TICK_INTERVAL_SEC", 60)


def main() -> None:
    logger.info("Trading loop started, interval=%ds", INTERVAL_SEC)
    while True:
        try:
            run_one_tick()
        except Exception as e:
            logger.exception("Tick failed: %s", e)
        time.sleep(INTERVAL_SEC)


if __name__ == "__main__":
    main()
