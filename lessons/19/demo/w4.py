class Task:
    def __init__(self, title):
        self.title = title
        self.done = False
    def complete(self):
        self.done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"
class UrgentTask(Task):
    def summary(self):
        return "URGENT: " + super().summary()
class ScheduledTask(Task):
    def __init__(self, title, due):
        super().__init__(title)
        self.due = due
    def summary(self):
        state = "done" if self.done else "pending"
        return f"{self.due} | {self.title} | {state}"

a = UrgentTask("Send")
b = ScheduledTask("Review", "Friday")
print(a.summary())
b.complete()
print(b.summary())
print(a.title, a.done)
