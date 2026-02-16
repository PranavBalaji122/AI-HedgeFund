"""FastAPI app for model inference."""
import logging
from datetime import datetime, timezone

from fastapi import FastAPI
from pydantic import BaseModel

from shared.logging_utils import configure_logging

configure_logging("modeling")
logger = logging.getLogger("modeling")

app = FastAPI(title="Modeling Service", version="0.1.0")


class PredictRequest(BaseModel):
    symbol: str
    ts_utc: datetime | None = None


class PredictResponse(BaseModel):
    symbol: str
    ts_utc: datetime
    signal: float
    model_version: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "modeling"}


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest) -> PredictResponse:
    """Return model signal for symbol. Placeholder implementation."""
    ts = req.ts_utc or datetime.now(timezone.utc)
    # In production: load model, get features from features service or Snowflake, infer
    return PredictResponse(
        symbol=req.symbol,
        ts_utc=ts,
        signal=0.0,
        model_version="v0.1",
    )
