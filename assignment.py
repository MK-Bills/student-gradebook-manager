import re

class Assignment:
    def __init__(self, name, weight=1):
        self.name = name
        self.weight = weight

    def __str__(self):
        return f"{self.name} (weight: {self.weight})"


class Homework(Assignment):
    def __init__(self, name, weight=1, due_date=""):
        super().__init__(name, weight)
        self.type = "homework"
        self.due_date = due_date

    def __str__(self):
        return f"{self.name} (Homework, weight: {self.weight}, due: {self.due_date})"


class Exam(Assignment):
    def __init__(self, name, weight=1, time_limit=60):
        super().__init__(name, weight)
        self.type = "exam"
        self.time_limit = time_limit

    def __str__(self):
        return f"{self.name} (Exam, weight: {self.weight}, time: {self.time_limit}min)"