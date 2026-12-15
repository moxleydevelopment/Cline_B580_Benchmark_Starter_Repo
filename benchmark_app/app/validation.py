from .config import MAX_ORDER_QUANTITY

def validate_order(order: dict) -> None:
    required = {"sku", "quantity"}
    missing = required - set(order)
    if missing:
        raise ValueError(f"missing required fields: {sorted(missing)}")
    if not isinstance(order["quantity"], int):
        raise ValueError("quantity must be an integer")
    if order["quantity"] <= 0:
        raise ValueError("quantity must be positive")
    if order["quantity"] > MAX_ORDER_QUANTITY:
        raise ValueError("quantity exceeds maximum")
