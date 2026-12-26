class Task:
    def __init__(self, title):
        self.title = title
        self.done = False
    def complete(self):
        self.done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"

class BadManager(Task):
    pass
bad = BadManager("all tasks")
bad.complete()
print(bad.done)  # Only one flag; no collection was completed.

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

a = Task("Review")
b = Task("Send")
m = TaskManager()
m.add(a)
m.add(b)
m.complete_at(1)
print(m.summaries())
print(a.done, b.done)
