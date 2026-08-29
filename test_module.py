
from module import clamp

def format_price(x):
    return f"${clamp(x, 0, 100):.2f}"

def test_format_price_clamps_high():
    assert format_price(150) == "$100.00"

def test_format_price_clamps_low():
    assert format_price(-10) == "$0.00"

def test_format_price_normal():
    assert format_price(42) == "$42.00"
