import argparse

def validate_symbol(value: str) -> str:
    value = value.upper()
    if not value.isalnum() or len(value) < 3:
        raise argparse.ArgumentTypeError(f"Invalid symbol format: {value}")
    return value

def validate_side(value: str) -> str:
    value = value.upper()
    if value not in ["BUY", "SELL"]:
        raise argparse.ArgumentTypeError(f"Invalid side: {value}. Must be BUY or SELL.")
    return value

def validate_order_type(value: str) -> str:
    value = value.upper()
    if value not in ["MARKET", "LIMIT"]:
        raise argparse.ArgumentTypeError(f"Invalid order type: {value}. Must be MARKET or LIMIT.")
    return value

def validate_quantity(value: str) -> float:
    try:
        qty = float(value)
        if qty <= 0:
            raise ValueError
        return qty
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid quantity: {value}. Must be a positive number.")

def validate_price(value: str) -> float:
    if value is None:
        return None
    try:
        price = float(value)
        if price <= 0:
            raise ValueError
        return price
    except ValueError:
        raise argparse.ArgumentTypeError(f"Invalid price: {value}. Must be a positive number.")
