class Task:
    def __init__(self, title):
        self.title = title
        self.done = False
    def complete(self):
        self.done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"

class RoutineTask(Task):
    pass

a = RoutineTask("Review")
b = RoutineTask("Send")
a.complete()
print(a.summary(), b.summary())
print(type(a) is RoutineTask)
