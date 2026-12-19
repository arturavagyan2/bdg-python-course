class Counter:
    def __init__(self, label, start=0):
        # A: validate and store instance state.
        pass

    def add(self, amount):
        # B: validate, update state, return success.
        # C: record each successful new value in this instance's history.
        pass

    def reset(self):
        # B: set this value to zero; return None.
        # C: record zero in this instance's history.
        pass

    def __str__(self):
        # D: return a description without changing state.
        pass
