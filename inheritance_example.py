class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"


class Dog(Animal):
    def __init__(self, name, breed):
        Animal.__init__(self, name)
        self.breed = breed


dog = Dog("Rex", "Labrador")
print(dog.breed, dog.name, dog.speak())