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

a = Task("A")
b = UrgentTask("B")
print(isinstance(b, UrgentTask), isinstance(b, Task))
print(isinstance(a, UrgentTask), type(b) is Task)
