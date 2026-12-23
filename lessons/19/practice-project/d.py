# ## D · Use the same operation · 10 min
# 
# Goal: Process mixed objects through a shared method.
# 
# Complete total_cost(items, quantity). Call each item's cost(quantity), add the results and return the total. Do not test class names. With Item(10) and BulkItem(10), quantity 3 costs 30 + 24 = 54. At quantity 2 the total is 40. Empty items return 0. Inputs are nonnegative integer prices and quantities; totals must not change stored prices.
# 
# Optional extra: Add a FixedItem whose cost ignores quantity and returns a fixed fee; leave total_cost unchanged.

class Item:
    def __init__(self, price):
        self.price = price
    def cost(self, quantity):
        return self.price * quantity

class BulkItem(Item):
    def cost(self, quantity):
        total = super().cost(quantity)
        if quantity >= 3:
            return total * 0.8
        return total

def total_cost(items, quantity):
    pass

# Test the threshold and empty input.
