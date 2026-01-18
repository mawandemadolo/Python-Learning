# Original Code (Before using inheritance)

class Book:
    def __init__(self, title, price, author, isbn):
        self.title = title
        self.price = price
        self.in_stock = True
        self.author = author
        self.isbn = isbn

    def get_info(self):
        return f"Title: {self.title}, Price: ${self.price}"

    def mark_out_of_stock(self):
        self.in_stock = False
        print(f"{self.title} is now out of stock")

    def apply_discount(self, percent):
        self.price = self.price * (1 - percent / 100)
        print(f"New price for {self.title}: ${self.price:.2f}")


class DVD:
    def __init__(self, title, price, director, runtime):
        self.title = title
        self.price = price
        self.in_stock = True
        self.director = director
        self.runtime = runtime

    def get_info(self):
        return f"Title: {self.title}, Price: ${self.price}"

    def mark_out_of_stock(self):
        self.in_stock = False
        print(f"{self.title} is now out of stock")

    def apply_discount(self, percent):
        self.price = self.price * (1 - percent / 100)
        print(f"New price for {self.title}: ${self.price:.2f}")


# Creating and using objects
book1 = Book("Python Programming", 29.99, "John Smith", "123-456-789")
dvd1 = DVD("Python Tutorial Videos", 19.99, "Jane Doe", "120 mins")

# Testing the objects
print("\nTesting Book:")
print(book1.get_info())
book1.apply_discount(20)
book1.mark_out_of_stock()

print("\nTesting DVD:")
print(dvd1.get_info())
dvd1.apply_discount(10)
dvd1.mark_out_of_stock()
