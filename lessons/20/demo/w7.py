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
        if not Task.valid_title(cleaned):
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
    @staticmethod
    def valid_title(text):
        return bool(text.strip())

print(Task.valid_title("Review"), Task.valid_title("  "))
task = Task("Review")
print(task.valid_title("Send"))
