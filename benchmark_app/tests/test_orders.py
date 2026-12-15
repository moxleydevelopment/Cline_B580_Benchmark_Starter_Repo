from app.inventory import load_inventory
from app.orders import process_order

def test_process_order():
    out=process_order({"sku":"SERVO","quantity":2}, load_inventory())
    assert out == {"sku":"SERVO","quantity":2,"total":15.0}

def test_process_discounted_order():
    out=process_order({"sku":"IMU","quantity":2,"discount_percent":50}, load_inventory())
    assert out["total"] == 18.0
