"""FastAPI app for feature extraction and feature builder."""
import logging
from datetime import datetime, timezone
from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

from shared.logging_utils import configure_logging

configure_logging("features")
logger = logging.getLogger("features")

app = FastAPI(title="Features Service", version="0.1.0")


class FeatureRequest(BaseModel):
    symbol: str
    ts_utc: datetime | None = None


class FeatureResponse(BaseModel):
    symbol: str
    ts_utc: datetime
    feature_set: dict[str, Any]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "features"}


@app.post("/features", response_model=FeatureResponse)
def get_features(req: FeatureRequest) -> FeatureResponse:
    """Build feature vector for symbol (optionally at ts_utc). Placeholder implementation."""
    ts = req.ts_utc or datetime.now(timezone.utc)
    # In production: pull bars + news from Snowflake, run NLP, return feature_set
    return FeatureResponse(
        symbol=req.symbol,
        ts_utc=ts,
        feature_set={"nlp_sentiment": 0.0, "bar_returns_1m": 0.0},
    )
