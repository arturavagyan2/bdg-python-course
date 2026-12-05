# ## D · Debug a wrong result with evidence · 10 min
# **Goal:** Use print tracing and a breakpoint to find a logic error.

# Copy practice-project/debug_total.py and follow debugger.md. The supplied function should sum all prices, but [4, 0, 7] prints 4 instead of 11. Before editing: add a temporary print inside the loop; set a breakpoint on the update; use Step Over and record total before and after the first iteration and whether a second iteration is reached. Then repair the control flow, remove trace prints, and test [4,0,7], [], [5]. If VS Code debugging is unavailable, record the same values using print and arrange a breakpoint rehearsal later.

# **Check:** Final results: 11, 0, 5. Record the original incorrect trace separately.

# **Extra (optional):** Test a negative price without changing the stated sum contract.
def total_prices(prices):
    total = 0
    for price in prices:
        total += price
        return total  # Investigate where this leaves the function.
    return total

print(total_prices([4, 0, 7]))
