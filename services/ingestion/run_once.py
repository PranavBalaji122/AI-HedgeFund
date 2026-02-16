"""One-off ingestion job: fetch bars + news, normalize, quality checks, write to Snowflake."""
import logging
import os
from datetime import datetime, timezone

from shared.config import get_env
from shared.logging_utils import configure_logging
from shared.snowflake_client import get_conn

configure_logging("ingestion")
logger = logging.getLogger("ingestion")


def run_ingestion() -> None:
    # Placeholder: in production, call real data providers and write to bars_1m / news_raw
    logger.info("Starting ingestion run")
    # Example: ensure tables exist, then insert sample or real data
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT CURRENT_TIMESTAMP()")
        ts = cur.fetchone()[0]
        logger.info("Snowflake connection OK at %s", ts)
        cur.close()
    logger.info("Ingestion run finished")


if __name__ == "__main__":
    run_ingestion()
