# In `practice-project/check_a.py`, the supplied total function is correct. Predict which check fails and which later line is skipped. Repair the mistaken expectation, then add checks for an empty list and one negative value. Do not change total to satisfy a wrong expectation. Run the file; explain what AssertionError means.
# Optional: Change the function deliberately in a scratch copy; show which check notices.

def total(values):
    return sum(values)

# Given checks to investigate, not completed independent work.
assert total([4, 6]) == 10
assert total([4, 6]) == 11
print("Reached the end")
