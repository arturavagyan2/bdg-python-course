class Task:
    def __init__(self):
        self.__note = "internal"
    def note(self):
        return self.__note

print(Task().note())
