class Task:
    def __init__(self, title):
        self.title = title
        self._done = False
    @property
    def title(self):
        return self._title
    @title.setter
    def title(self, value):
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("blank title")
        self._title = cleaned
    @property
    def done(self):
        return self._done
    def complete(self):
        self._done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"

task = Task("  Review  ")
print(task.title)
try:
    task.title = "   "
except ValueError:
    print("Rejected")
print(task.title)
task.title = "Send"
print(task.summary())
