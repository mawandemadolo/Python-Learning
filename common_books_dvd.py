class Common:
    def __init__(self, title, price):
        self.title = title
        self.price = price
        self.in_stock = True

    def get_info(self):
        return f"\nTitle: {self.title}, Price: ${self.price}"

    def mark_out_of_stock(self):
        self.in_stock = False
        print(f"{self.title} is now out of stock")

    def apply_discount(self, percent):
        self.price = self.price * (1 - percent / 100)
        print(f"New price for {self.title}: ${self.price:.2f}")

class Book(Common):
    def __init__(self, title, price, author, isbn):
        super().__init__(title, price)
        self.author = author
        self.isbn = isbn

class DVD(Common):
    def __init__(self, title, price, director, runtime):
        super().__init__(title, price)
        self.director = director
        self.runtime = runtime

# Test the inheritance
book1 = Book("The Phoenix Project", 29.99, "Gene Kim", "123-456-789")
dvd1 = DVD("Python for Everybody (Coursera)", 19.99, "Steve Oney", "120 mins")

print(book1.get_info())
book1.apply_discount(50)
print(f"Author: {book1.author}")
print(dvd1.get_info())
dvd1.mark_out_of_stock()
print(f"Director: {dvd1.director}")
