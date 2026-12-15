import pytest
from app.calculator import calculate_total

def test_calculate_total(): assert calculate_total(12.5, 4) == 50.0
def test_discount(): assert calculate_total(100, 2, 25) == 150.0
@pytest.mark.parametrize("discount", [-1, 101])
def test_invalid_discount(discount):
    with pytest.raises(ValueError): calculate_total(10, 1, discount)
