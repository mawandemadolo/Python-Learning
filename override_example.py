class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self): # Overriding the speak method
        return f"{self.name} barks loudly!"

# Usage
my_dog = Dog("Buddy", "Golden Retriever")
print(my_dog.speak()) 