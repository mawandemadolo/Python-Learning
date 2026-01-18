from random import randrange

class Pet:
    boredom_decrement = 4
    hunger_decrement = 6
    boredom_threshold = 5
    hunger_threshold = 10
    sounds = ['Woof']

    def __init__(self, name="Kitty"):
        self.name = name
        self.hunger = randrange(self.hunger_threshold)
        self.boredom = randrange(self.boredom_threshold)
        self.sounds = self.sounds[:]

    def clock_tick(self):
        self.boredom += 1
        self.hunger += 1

    def mood(self):
        if self.hunger <= self.hunger_threshold and \
                self.boredom <= self.boredom_threshold:
            return "happy"
        elif self.hunger > self.hunger_threshold:
            return "hungry"
        else:
            return "bored"

    def __str__(self):
        state = "\tI'm {}. I feel {}.".format(self.name, self.mood())
        return state

    def hi(self):
        random_sound = self.sounds[randrange(len(self.sounds))]
        print('\t\t{} says {}'.format(self.name,
                                      random_sound))
        self.reduce_boredom()

    def teach(self, word):
        self.sounds.append(word)
        self.reduce_boredom()

    def feed(self):
        self.reduce_hunger()

    def reduce_hunger(self):
        self.hunger = max(0, self.hunger - self.hunger_decrement)

    def reduce_boredom(self):
        self.boredom = max(0, self.boredom - self.boredom_decrement)

# Enter code for Q5 here
p1 = Pet("Fido")
print(p1)

# Enter code for Q12 here
def tick_100_times(pet):
    for i in range(100):
        pet.clock_tick()

for i in range(10):
    p1.hi()

p2 = Pet("Astro")
p3 = Pet("Cosmo")
print("Same names? {}".format(p2.name == p3.name))
print("Same hunger? {}".format(p2.hunger == p3.hunger))
print("Same hunger threshold? {}".format(p2.hunger_threshold == p3.hunger_threshold))

print("p2 and p3 same sounds attempt 1: {}".format(p2.sounds == p3.sounds))
print("p2 and p3 same sounds attempt 2: {}".format(p2.sounds is p3.sounds))
print("p1 and p2 same sounds attempt 1: {}".format(p1.sounds == p2.sounds))
print("p1 and p2 same sounds attempt 2: {}".format(p1.sounds is p2.sounds))

# RUN THIS CODE, BUT DON'T EDIT IT
all_pets = []
for name in ["Mari", "Duke", "Cane", "Darcy", "Zozo"]:
    p = Pet(name)
    all_pets.append(p)

for pet in all_pets:
    iterate = randrange(25,100)
    for i in range(iterate):
        pet.clock_tick()

for pet in all_pets:
    print(pet)
