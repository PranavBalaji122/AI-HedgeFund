from datetime import datetime
from pydantic import BaseModel, Field


class Bar(BaseModel):
    """1-minute OHLCV bar."""
    symbol: str
    ts_utc: datetime
    open: float
    high: float
    low: float
    close: float
    volume: float
    source: str = "ingestion"


class BarLatest(Bar):
    """Latest bar per symbol (view contract)."""
    pass
