# ## B · Protect a valid value · 12 min
# 
# Goal: Validate construction and assignment through one property.
# 
# Implement Limit(limit) with a public limit property backed by _limit. Integer values 0 through 100 are valid. Reject other integers with ValueError, during construction and assignment. A rejected assignment must leave the old value unchanged. Use x.limit, not x.limit(). Test both endpoints and -1/101.
# 
# Optional extra: Add a read-only remaining property equal to 100 - limit.

class Limit:
    def __init__(self, limit):
        # Route initialization through the public property.
        pass
    @property
    def limit(self):
        pass
    @limit.setter
    def limit(self, value):
        pass

# Check construction, valid updates and rejected updates.
