from app.inventory import load_inventory, get_item

def test_inventory_lookup():
    inv=load_inventory(); assert get_item("PI5", inv)["unit_price"] == 80.0
