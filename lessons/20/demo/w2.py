class Task:
    def __init__(self, title):
        self.title = title
        self.done = False
    def complete(self):
        self.done = True
    def summary(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"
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

shared = Task("Review")
left = TaskManager()
right = TaskManager()
left.add(shared)
right.add(shared)
shared.complete()
print(left.summaries(), right.summaries())
left.add(Task("Send"))
print(len(left._tasks), len(right._tasks))
