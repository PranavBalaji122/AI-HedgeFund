from datetime import datetime
from decimal import Decimal
from enum import Enum
from pydantic import BaseModel, Field


class Side(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderStatus(str, Enum):
    PENDING = "PENDING"
    FILLED = "FILLED"
    PARTIALLY_FILLED = "PARTIALLY_FILLED"
    CANCELLED = "CANCELLED"
    REJECTED = "REJECTED"


class Order(BaseModel):
    order_id: str
    symbol: str
    side: Side
    quantity: Decimal
    order_type: str = "LIMIT"
    limit_price: Decimal | None = None
    ts_utc: datetime = Field(default_factory=datetime.utcnow)
    status: OrderStatus = OrderStatus.PENDING


class Fill(BaseModel):
    fill_id: str
    order_id: str
    symbol: str
    side: Side
    quantity: Decimal
    price: Decimal
    ts_utc: datetime = Field(default_factory=datetime.utcnow)


class OrderRequest(BaseModel):
    """Request to sim exchange or OMS."""
    symbol: str
    side: Side
    quantity: float
    order_type: str = "LIMIT"
    limit_price: float | None = None


class FillEvent(BaseModel):
    """Fill notification from exchange."""
    fill_id: str
    order_id: str
    symbol: str
    side: Side
    quantity: float
    price: float
    ts_utc: datetime = Field(default_factory=datetime.utcnow)
