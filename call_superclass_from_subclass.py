class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, my name is {self.name}!"

class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

    def greet(self):
        return super().greet() + " I am a student."

s = Student("Mawande", 12)
print(s.greet())
print(s.grade)
