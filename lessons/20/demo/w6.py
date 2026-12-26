class Task:
    def __init__(self):
        self.__note = "parent"
    def note(self):
        return self.__note

class UrgentTask(Task):
    def __init__(self):
        super().__init__()
        self.__note = "child"
    def child_note(self):
        return self.__note

job = UrgentTask()
print(job.note(), job.child_note())
print(job._Task__note, job._UrgentTask__note)
