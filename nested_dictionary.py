inventory = {
    "Apples": {"Price": 1.50, "Stock": 10},
    "Bananas": {"Price": 1.00, "Stock": 12},
    "Eggs": {"Price": 3.00, "Stock": 7},
    "Milk": {"Price": 3.50, "Stock": 20},
    "Oranges": {"Price": 0.75, "Stock": 35},
    "Avocados": {"Price": 2.50, "Stock": 5}
}

avo_price = inventory["Avocados"]["Price"]

milk_cartons = inventory["Milk"]["Stock"]
print("Milk Cartons: ", milk_cartons)

inventory["Celery"] = {"Price": 1.25, "Stock": 15}

for item, details in inventory.items():
    print(f"\n{item} \n\tPrice: {details['Price']} \n\tStock: {details['Stock']}")

