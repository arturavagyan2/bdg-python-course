# ## E · Refactor a working score sheet · 33 min
# 
# Goal: Assign responsibilities to collaborating objects and preserve behavior.
# 
# Run **E0 · Working application** first. Refactor it in E1:
# - `Score(name, value)` owns one score. Its `value` property accepts integers 0..100. Invalid creation/assignment raises `ValueError`; rejected assignment keeps the old value.
# - `ScoreSheet()` owns a fresh `_scores` list. `record(score)` stores a Score object. `total()` returns the sum; `values()` returns a fresh list of numbers in insertion order. Empty results are `0` and `[]`. Duplicate names are allowed.
# 
# Change calls from `record(name, value)` to `record(Score(name, value))`. Preserve existing totals/order. Use composition, not `ScoreSheet(Score)`. No menu, files or extra method types.
# 
# Check: values 40 and 60 give total 100 and `[40, 60]`. Change the first Score.value to 50: expect 110 and `[50, 60]`. Editing the returned number list must not alter the sheet.
# 
# Optional extra: Add average() returning 0 for an empty sheet and otherwise total/count.

class ScoreSheet:
    def __init__(self):
        self.rows = []
    def record(self, name, value):
        if value < 0 or value > 100:
            raise ValueError("score out of range")
        self.rows.append({"name": name, "value": value})
    def total(self):
        return sum([row["value"] for row in self.rows])
    def values(self):
        return [row["value"] for row in self.rows]

sheet = ScoreSheet()
sheet.record("A", 40)
sheet.record("B", 60)
assert sheet.total() == 100
assert sheet.values() == [40, 60]
