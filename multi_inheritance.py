class Swimmer:
    def swim(self):
        return "Swimming!"

class Flyer:
    def fly(self):
        return "Flying!"

class FlyingFish(Swimmer, Flyer):
    pass

fishy = FlyingFish()
fishy.swim()
fishy.fly()

print(fishy.swim())
print(fishy.fly())
