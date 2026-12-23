class Task:
    def __init__(self, title):
        self.title = title
        self.done = False
    def complete(self):
        self.done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"

class ScheduledTask(Task):
    def __init__(self, title, due):
        self.due = due

print(ScheduledTask("Review", "Friday").summary())
