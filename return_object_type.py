class Recipe:
    def __init__(self, ingredients):
        self.ingredients = ingredients

    def without(self, to_remove):
        new_ingredients = [ing for ing in self.ingredients if ing not in to_remove]

        return Recipe(new_ingredients)

pizza = Recipe(['dough', 'tomato sauce', 'mozzarella', 'basil', 'olive oil'])
pizza_without_basil = pizza.without(['basil'])

print(type(pizza_without_basil))
print(pizza_without_basil.ingredients)

