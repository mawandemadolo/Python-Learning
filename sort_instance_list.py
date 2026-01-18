class Fruit:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __lt__(self, other_instance):
        return self.price < other_instance.price

    def sort_priority(self):
        return self.name

fruit_list =[
    Fruit('banana', 10),
    Fruit('apple', 5),
    Fruit('orange', 30),
    Fruit('grape', 15),
    Fruit('mango', 50)
]

### Option 1
for fruit in sorted(fruit_list):
    print(fruit.name, fruit.price)
print()

### Option 2
for fruit in sorted(fruit_list, key=lambda fruit: fruit.price):
    print(fruit.name, fruit.price)
print()

### Option 3
for fruit in sorted(fruit_list, key=Fruit.sort_priority):
    print(fruit.name)
