import pytest
from app.validation import validate_order

def test_valid_order(): validate_order({"sku":"PI5","quantity":1})
def test_missing_sku():
    with pytest.raises(ValueError): validate_order({"quantity":1})
def test_excess_quantity():
    with pytest.raises(ValueError): validate_order({"sku":"PI5","quantity":26})
