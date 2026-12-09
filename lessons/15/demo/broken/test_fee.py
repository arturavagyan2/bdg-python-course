from fee import fee

def test_fee_four_items():
    assert fee(4) == 8
