class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def get_x(self):
        return self.x * 2

    def get_y(self):
        return self.y * 2

p1 = Point(10, 20)
p2 = Point(30, 40)

print(p1.get_x(), p1.get_y())
print(p2.get_x(), p2.get_y())
