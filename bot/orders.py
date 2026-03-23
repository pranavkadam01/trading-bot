import logging
from typing import Optional
from .client import BinanceFuturesClient

logger = logging.getLogger(__name__)

def place_order(client: BinanceFuturesClient, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None):
    endpoint = "/fapi/v1/order"
    
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }
    
    if order_type == "LIMIT":
        params["timeInForce"] = "GTC"
        params["price"] = price

    logger.info(f"Initiating {order_type} {side} order for {quantity} {symbol}")
    
    return client.post(endpoint, params=params)
