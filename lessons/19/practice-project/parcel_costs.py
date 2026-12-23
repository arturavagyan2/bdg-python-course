# ## E · Compare parcel costs · 33 min
# 
# **Goal:** Combine shared validation, extended/replaced behavior and polymorphic aggregation in a different domain.
# 
# Implement the incomplete classes and function below. Inputs are integer classroom weight/cost units; these are simplified formulas, not shipping prices.
# - `Parcel(weight)` is supplied: weight must be positive, otherwise `ValueError`. `cost()` returns `5 + 2*weight`.
# - `ExpressParcel(weight, surcharge)` reuses parent initialization, stores a nonnegative surcharge (negative raises `ValueError`), and extends the parent cost by adding the surcharge. Zero surcharge is valid.
# - `PickupParcel(weight)` inherits initialization but replaces the cost calculation with `2*weight`: there is no fixed 5-unit charge. Do not override its initializer unnecessarily.
# - `total_cost(parcels)` calls `cost()` on each object and returns the sum, in any mixture/order. Empty input gives 0. No type-name or isinstance branches in this function. None of these queries may mutate objects.
# 
# Example: `Parcel(3)`, `ExpressParcel(3,4)` and `PickupParcel(3)` cost 11, 15 and 6; total 32. Calling again must still give 32. This requires two different override decisions, not just changing the nouns in the Task example.
# 
# Test a new weight, zero surcharge, invalid construction in every subtype, mixed order, empty input and repeated calls. Check `isinstance(express, Parcel)` separately from the total calculation. Spend 20 min implementing, 9 min testing/explaining, 4 min saving/local commit/push. No manager, menu, files, properties or new library.
# 
# **Optional extra:** Add a `CappedParcel(weight, maximum)` returning the smaller of its ordinary parent cost and a nonnegative maximum. Leave total_cost unchanged.

class Parcel:
    def __init__(self, weight):
        if weight <= 0:
            raise ValueError("weight must be positive")
        self.weight = weight
    def cost(self):
        return 5 + 2 * self.weight

class ExpressParcel(Parcel):
    def __init__(self, weight, surcharge):
        pass
    def cost(self):
        pass

class PickupParcel(Parcel):
    def cost(self):
        pass

def total_cost(parcels):
    pass

# Write and run your checks: results, state, mixed order and rejected inputs.
