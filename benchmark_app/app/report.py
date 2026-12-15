def summarize_orders(processed_orders: list[dict]) -> dict:
    return {
        "order_count": len(processed_orders),
        "total_revenue": round(sum(o["total"] for o in processed_orders), 2),
        "total_units": sum(o["quantity"] for o in processed_orders),
    }
