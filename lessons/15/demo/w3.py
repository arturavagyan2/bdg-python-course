import pytest

def require_count(count):
    if count < 0:
        raise ValueError("Negative count")
    return count

def test_negative_count():
    with pytest.raises(ValueError):
        require_count(-1)

def test_positive_count():
    assert require_count(3) == 3
