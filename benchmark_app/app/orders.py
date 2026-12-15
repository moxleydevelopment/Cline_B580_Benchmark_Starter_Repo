from .calculator import calculate_total
from .inventory import get_item
from .validation import validate_order

def process_order(order: dict, inventory: dict) -> dict:
    validate_order(order)
    item = get_item(order["sku"], inventory)
    total = calculate_total(item["unit_price"], order["quantity"], order.get("discount_percent", 0))
    return {"sku": order["sku"], "quantity": order["quantity"], "total": total}
