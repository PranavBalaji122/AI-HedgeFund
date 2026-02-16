"""Snowflake connection and query helpers. Used by ingestion, features, modeling, trading_loop."""
import os
from contextlib import contextmanager
from typing import Any, Generator

import snowflake.connector  # type: ignore


def get_connection_params() -> dict[str, Any]:
    return {
        "account": os.environ["SNOWFLAKE_ACCOUNT"],
        "user": os.environ["SNOWFLAKE_USER"],
        "password": os.environ["SNOWFLAKE_PASSWORD"],
        "warehouse": os.environ.get("SNOWFLAKE_WAREHOUSE", ""),
        "database": os.environ.get("SNOWFLAKE_DATABASE", ""),
        "schema": os.environ.get("SNOWFLAKE_SCHEMA", "PUBLIC"),
    }


@contextmanager
def get_conn() -> Generator[snowflake.connector.SnowflakeConnection, None, None]:
    """Context manager for a Snowflake connection. Ensures close on exit."""
    conn = snowflake.connector.connect(**get_connection_params())
    try:
        yield conn
    finally:
        conn.close()
