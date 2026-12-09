def line_total(price, quantity):
    return price * quantity

assert line_total(3, 4) == 12
assert line_total(3, 0) == 0
print("Checks passed")
