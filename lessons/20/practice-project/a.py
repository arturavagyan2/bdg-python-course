# ## A · Store and use an object · 9 min
# 
# Goal: Model a has-a relationship without inheritance.
# 
# Metric stores a value. Implement Report(metric) with an attribute metric and a total() method that reads the current metric.value. Report is not a subclass of Metric. After m=Metric(4), r=Report(m), changing m.value to 7 must make r.total() return 7. A report using a different Metric stays independent.
# 
# Optional extra: Create a second report that shares m and verify both observe its update.

class Metric:
    def __init__(self, value):
        self.value = value

class Report:
    def __init__(self, metric):
        pass
    def total(self):
        pass

# Check the report before and after changing the metric.
