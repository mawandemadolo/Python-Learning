class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

class Dog(Animal): # Dog inherits from Animal
    def __init__(self, name, breed):
        super().__init__(name) # Call parent's constructor
        self.breed = breed

# Usage section
my_dog = Dog("Buddy", "Golden Retriever")
print(my_dog.speak())