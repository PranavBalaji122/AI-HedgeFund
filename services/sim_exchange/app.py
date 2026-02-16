"""Simulated exchange: accept orders, return fills."""
import logging
import uuid
from datetime import datetime, timezone

from fastapi import FastAPI
from pydantic import BaseModel

from shared.logging_utils import configure_logging

configure_logging("sim_exchange")
logger = logging.getLogger("sim_exchange")

app = FastAPI(title="Sim Exchange", version="0.1.0")

# In-memory state for local testing
orders_store: list[dict] = []
fills_store: list[dict] = []


class OrderRequest(BaseModel):
    symbol: str
    side: str  # BUY | SELL
    quantity: float
    order_type: str = "LIMIT"
    limit_price: float | None = None


class OrderResponse(BaseModel):
    order_id: str
    symbol: str
    side: str
    quantity: float
    order_type: str
    limit_price: float | None
    status: str
    ts_utc: datetime


class FillResponse(BaseModel):
    fill_id: str
    order_id: str
    symbol: str
    side: str
    quantity: float
    price: float
    ts_utc: datetime


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "sim_exchange"}


@app.post("/orders", response_model=OrderResponse)
def submit_order(req: OrderRequest) -> OrderResponse:
    """Accept order and immediately fill at limit_price (or mid) for sim."""
    order_id = str(uuid.uuid4())
    price = req.limit_price if req.limit_price is not None else 100.0
    ts = datetime.now(timezone.utc)
    order = {
        "order_id": order_id,
        "symbol": req.symbol,
        "side": req.side,
        "quantity": req.quantity,
        "order_type": req.order_type,
        "limit_price": req.limit_price,
        "status": "FILLED",
        "ts_utc": ts,
    }
    orders_store.append(order)
    fill = {
        "fill_id": str(uuid.uuid4()),
        "order_id": order_id,
        "symbol": req.symbol,
        "side": req.side,
        "quantity": req.quantity,
        "price": price,
        "ts_utc": ts,
    }
    fills_store.append(fill)
    logger.info("Order %s filled at %s", order_id, price)
    return OrderResponse(**order)


@app.get("/orders")
def list_orders() -> list[OrderResponse]:
    return [OrderResponse(**o) for o in orders_store]


@app.get("/fills")
def list_fills() -> list[FillResponse]:
    return [FillResponse(**f) for f in fills_store]
