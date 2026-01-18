class Point:

    def __init__(self, init_x, init_y):
        self.x = init_x
        self.y = init_y

    def __add__(self):
        return self.x + self.y

    def __sub__(self):
        return self.x - self.y

    def __mul__(self):
        return self.x * self.y

    def __div__(self):
        return self.x / self.y

p1 = Point(10, 20)
p2 = Point(30, 40)

print(p1.__add__(), p2.__sub__())
print(p1.__mul__(), p2.__div__())
