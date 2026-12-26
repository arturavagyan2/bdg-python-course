class Task:
    def __init__(self, title):
        self.title = title
    @property
    def title(self):
        return self._title
    @title.setter
    def title(self, value):
        self.title = value

Task("Review")
