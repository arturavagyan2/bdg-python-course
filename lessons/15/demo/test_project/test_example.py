def line_total(price, quantity):
    return price * quantity

def test_line_total_multiple_items():
    assert line_total(3, 4) == 12
