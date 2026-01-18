class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def disclaimer(f):
        def wrapper(self):
            f(self)
            print("Disclaimer: not a real car!")
        return wrapper

    @disclaimer
    def beep(self):
        print(f"{self.model} says beep!")

mustang = Car("Ford", "Mustang")
mustang.beep()
# Should log:
#   Mustang says beep!
#   Disclaimer: not a real car!