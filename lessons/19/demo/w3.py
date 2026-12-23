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
        print("child starts", title, due)
        super().__init__(title)
        print("parent stored", self.title, self.done)
        self.due = due
        print("child ends", self.due)

job = ScheduledTask("Review", "Friday")
print(job.summary(), job.due)
