# ## R · Trace an instance method · 5 min
# 
# Goal: Connect a method call to stored state.
# 
# Predict both printed values. Run the cell and explain why the stored value differs from the returned value. Repair increase so it updates the counter and returns the new value. Check a second counter stays at 5.
# 
# Optional extra: Add a decrease method and check the two operations in sequence.

class Counter:
    def __init__(self, value):
        self.value = value
    def increase(self, amount):
        return self.value + amount

first = Counter(5)
second = Counter(5)
print(first.increase(2))
print(first.value)
