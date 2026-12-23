class Task:
    def __init__(self, title):
        self.title = title
        self.done = False
    def complete(self):
        self.done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"

class BadTask(Task):
    def summary(self, prefix):
        return prefix + self.title

print(BadTask("Send").summary())
