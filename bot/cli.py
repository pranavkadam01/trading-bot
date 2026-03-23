import sys
import os
import argparse
import logging
from dotenv import load_dotenv
from .logging_config import setup_logging
from .validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from .client import BinanceFuturesClient
from .orders import place_order

# Load environment variables from .env file
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")
# ==========================================

def main():
    setup_logging()
    logger = logging.getLogger(__name__)

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", type=validate_symbol, required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", type=validate_side, required=True, help="Order side (BUY/SELL)")
    parser.add_argument("--type", type=validate_order_type, required=True, dest="order_type", help="Order type (MARKET/LIMIT)")
    parser.add_argument("--quantity", type=validate_quantity, required=True, help="Quantity to trade")
    parser.add_argument("--price", type=validate_price, required=False, help="Price (Required for LIMIT orders)")

    args = parser.parse_args()

    # Extra validation for LIMIT orders
    if args.order_type == "LIMIT" and args.price is None:
        print("ERROR: --price is required for LIMIT orders.")
        sys.exit(1)
        
    if args.order_type == "MARKET" and args.price is not None:
        logger.warning("Price provided for MARKET order will be ignored.")

    print("\n--- Order Request Summary ---")
    print(f"Symbol:   {args.symbol}")
    print(f"Side:     {args.side}")
    print(f"Type:     {args.order_type}")
    print(f"Quantity: {args.quantity}")
    if args.order_type == "LIMIT":
        print(f"Price:    {args.price}")
    print("-----------------------------\n")

    if not API_KEY or not API_SECRET:
        print("ERROR: API keys not configured. Please add them in your .env file.")
        logger.error("API credentials missing. Execution halted.")
        sys.exit(1)

    try:
        client = BinanceFuturesClient(api_key=API_KEY, api_secret=API_SECRET)
        
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price if args.order_type == "LIMIT" else None
        )
        
        print("\n--- Order Response ---")
        print("Status: SUCCESS")
        print(f"Order ID:    {response.get('orderId')}")
        print(f"Status:      {response.get('status')}")
        print(f"ExecutedQty: {response.get('executedQty')}")
        
        avg_price = response.get('avgPrice')
        if avg_price and float(avg_price) > 0:
            print(f"Avg Price:   {avg_price}")
            
        print("----------------------\n")
        logger.info(f"Order successfully placed: ID {response.get('orderId')}")
        
    except Exception as e:
        print("\n--- Order Response ---")
        print("Status: FAILURE")
        print(f"Error Details: {str(e)}")
        print("----------------------\n")
        logger.error(f"Failed to place order: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
