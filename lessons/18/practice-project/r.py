# R · Trace familiar dictionary state
# **Goal:** Retrieve arguments, returns and mutation before classes.
# Predict the return from add_units(first,3) and both dictionary quantities. Then run. Add a call that changes only second by2. Explain what selects the dictionary. This retrieves ordinary functions; do not introduce classes yet.
# **Expected behavior:** The first call changes first only. A function without return supplies None even when it changes data.
# **Optional extra:** Predict a zero change before running.

def add_units(item, amount):
    item["quantity"] += amount

first = {"quantity": 2}
second = {"quantity": 7}
# Predict return and both quantities before calling add_units(first, 3).
