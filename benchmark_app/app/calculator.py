def calculate_total(price: float, quantity: int, discount_percent: float = 0.0) -> float:
    if price < 0:
        raise ValueError("price cannot be negative")
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return round(price * quantity * (1 - discount_percent / 100), 2)
