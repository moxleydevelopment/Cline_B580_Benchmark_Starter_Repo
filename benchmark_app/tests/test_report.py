from app.report import summarize_orders

def test_summary():
    assert summarize_orders([{"quantity":2,"total":15.0},{"quantity":1,"total":80.0}]) == {"order_count":2,"total_revenue":95.0,"total_units":3}
