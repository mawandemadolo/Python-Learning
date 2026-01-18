class ShoppingCart:

    def __init__(self, init_items):
        self.items = init_items

    def __add__(self, other_cart):
        return ShoppingCart(self.items + other_cart.items)

cart1 = ShoppingCart(['eggs', 'butter', 'milk'])
cart2 = ShoppingCart(['apples', 'strawberries'])
combined_cart = cart1 + cart2

print(combined_cart.items)
