# List of SKUs
products = [
    'SHIRT001',
    'PANT002',
    'HAT003',
    'SHOE004',
    'SOCK005',
    'BELT006',
    'SCARF007',
    'GLOVE008',
    'JACKET009',
    'DRESS010'
]

# Task 1: Add '-AWS' to the end of each SKU
modified_skus = list(map(lambda sku: sku + '-AWS', products))


# Task 2: Get only SKUs that start with 'S'
s_products = list(filter(lambda sku: sku.startswith('S'), products))

# Print Results:

print("\nSKUs with AWS suffix:")

for sku in modified_skus:
    print(sku)

print("\nSKUs that start with 'S':")
for sku in s_products:
    print(sku)