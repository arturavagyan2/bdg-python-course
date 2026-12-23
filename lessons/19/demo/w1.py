class PlainTask:
    def __init__(self, title):
        self.title = title
        self.done = False
    def complete(self):
        self.done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"
class UrgentTask:
    def __init__(self, title):
        self.title = title
        self.done = False
    def complete(self):
        self.done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"URGENT: [{mark}] {self.title}"

a = PlainTask("Review")
b = UrgentTask("Send")
b.complete()
print(a.summary())
print(b.summary())
