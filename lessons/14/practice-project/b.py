# ## B · Convert a batch without losing valid values · 14 min
# **Goal:** Handle only the expected conversion error and continue useful work.

# Complete total_integers(texts), returning the sum of valid integer texts. Skip only values that raise ValueError. Zero and negative integers are valid; do not reject them. Print calls for ["3", "bad", "0", "-2"] and []. Keep input/printing out of the function. Check where the addition belongs so a failed conversion cannot reuse the previous number.

# **Check:** Results are 1 and 0. ["bad","4"] returns 4; ["2.5"] returns 0 because int rejects that notation.

# **Extra (optional):** Return a tuple of total and skipped count.
def total_integers(texts):
    total = 0
    # Convert one text at a time; skip ValueError only.
    return total

# Add calls and compare results.
