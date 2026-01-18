from datetime import datetime
CURRENT_YEAR = datetime.now().year

class Person:
    def __init__(self, name, year_born):
        self.name = name
        self.year_born = year_born

    def get_age(self):
        return CURRENT_YEAR - self.year_born

    def __str__(self):
        return f"{self.name}, {self.get_age()}"

class Student(Person):
    def __init__(self, name, year_born):
        super().__init__(name, year_born)
        self.knowledge = 0

    def __str__(self):
        return f"{super().__str__()}, Knowledge: {self.knowledge}"

    def learn(self):
        self.knowledge += 1

alice = Student("Alice Smith", 1990)
alice.learn()

print(alice)
print(alice.knowledge)
