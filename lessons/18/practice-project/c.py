# C · Keep history separate and trace an alias
# **Goal:** Initialize per-instance mutable state and understand references.
# Extend your own Counter: create a fresh empty history list in __init__. After each successful add append the resulting value, not the amount. Rejected adds append nothing. Every reset appends0 (even if value was already0) and still returns None. Do not replace history during add/reset.
# For Counter("Steps",2), add3, reject0, then reset: history is [5,0]. A second counter's history stays empty. Now alias=first; alias.add(4) changes first to4 and appends4 to that same history. Verify alias is first. A new Counter call creates a different object.
# Edit/rerun the class cell and create fresh test instances; do not run tests against older instances of an earlier class definition.
# **Optional extra:** Add to the second counter and verify both histories separately.

# Work in counter.py and check_work.py; the notebook has the same task.
# This activity entry file does not duplicate the class.
