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
    @classmethod
    def from_text(cls, text):
        title, status = text.split("|")
        status = status.strip()
        if status not in ["pending", "done"]:
            raise ValueError("unknown status")
        task = cls(title.strip())
        if status == "done":
            task.complete()
        return task
class UrgentTask(Task):
    def summary(self):
        return "URGENT: " + super().summary()
class TaskManager:
    def __init__(self):
        self._tasks = []
    def add(self, task):
        self._tasks.append(task)
    def summaries(self):
        return [task.summary() for task in self._tasks]
    def complete_at(self, index):
        if index < 0 or index >= len(self._tasks):
            return False
        self._tasks[index].complete()
        return True
