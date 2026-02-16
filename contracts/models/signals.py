from datetime import datetime
from pydantic import BaseModel, Field


class FeatureSet(BaseModel):
    """NLP + other features for a symbol at a timestamp."""
    symbol: str
    ts_utc: datetime
    feature_set: dict  # flexible key-value features
    created_at_utc: datetime = Field(default_factory=datetime.utcnow)


class Prediction(BaseModel):
    """Model output: e.g. return forecast or signal."""
    prediction_id: str
    symbol: str
    ts_utc: datetime
    signal: float
    model_version: str | None = None
    created_at_utc: datetime = Field(default_factory=datetime.utcnow)
