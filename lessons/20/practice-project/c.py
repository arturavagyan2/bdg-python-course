# ## C · Share a rule with a static method · 8 min
# 
# Goal: Use a class-related function that needs no instance.
# 
# Implement Interval.valid_bounds(low, high) as a static method: return True when low <= high, otherwise False. Use it from __init__ before storing low/high; invalid bounds raise ValueError. Inputs are integers. Check the helper on the class before creating any object. Equal bounds are allowed. Do not add a self or cls parameter to the helper.
# 
# Optional extra: Add contains(value) as an instance method and explain why it needs self.

class Interval:
    @staticmethod
    def valid_bounds(low, high):
        pass
    def __init__(self, low, high):
        pass

# Check helper calls and object creation separately.
