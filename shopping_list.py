def process_data(inventory, groceryList = ["Apples", "Eggs", "Milk", "Avocados", "Broccoli", "Celery", "Cherries"]):
    availableItems = []
    unavailableItems = []
    totalCost = 0.0

    for item in groceryList:
        if item in inventory:
            availableItems = availableItems + [item]
            totalCost = totalCost + inventory[item]["Price"]
        else:
            unavailableItems = unavailableItems + [item]

    print("availableItems = ",  availableItems)
    print("unavailableItems = ",  unavailableItems)
    print("totalCost = ", totalCost)

process_data(inventory = {
    "Apples": {"Price": 1.50, "Stock": 10},
    "Bananas": {"Price": 1.00, "Stock": 12},
    "Eggs": {"Price": 3.00, "Stock": 7},
    "Milk": {"Price": 3.50, "Stock": 20},
    "Oranges": {"Price": 0.75, "Stock": 35},
    "Avocados": {"Price": 2.50, "Stock": 5}
})

