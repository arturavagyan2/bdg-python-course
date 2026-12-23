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
class ScheduledTask(Task):
    def __init__(self, title, due):
        super().__init__(title)
        self.due = due
    def summary(self):
        state = "done" if self.done else "pending"
        return f"{self.due} | {self.title} | {state}"

def task_report(jobs):
    return [job.summary() for job in jobs]

jobs = [Task("Review"), UrgentTask("Send")]
jobs[1].complete()
print(task_report(jobs))
print(task_report([]))

class TaskManager:
    def __init__(self):
        self.tasks = []
    def add(self, task):
        self.tasks.append(task)
    def summaries(self):
        return task_report(self.tasks)

manager = TaskManager()
manager.add(Task("Review"))
manager.add(UrgentTask("Send"))
manager.tasks[1].complete()
print(manager.summaries())
