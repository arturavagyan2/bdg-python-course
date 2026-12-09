import pytest

@pytest.fixture
def stock():
    return {"pens": 3}

def test_change_stock(stock):
    stock["pens"] = 1
    assert stock["pens"] == 1

def test_original_stock(stock):
    assert stock["pens"] == 3
