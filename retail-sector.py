inventory = {
    "Kente Cloth": 45,
    "Shekere Rattle": 12,
    "Djembe Drum": 8,
    "Moringa Oil": 75,
    "Fez Cap": 20
}
print("1. Initial Product Inventory:")
print(inventory)
print("-" * 30)
inventory["Baobab Powder"] = 55  
inventory["Kente Cloth"] = 50
print("2. Inventory after Addition and Update:")
print(inventory)
print("-" * 30)
def get_low_stock_products(stock_data):
    low_stock = {}
    for product, quantity in stock_data.items():
        if quantity < 10:
            low_stock[product] = quantity
    return low_stock

low_stock_items = get_low_stock_products(inventory)
print("3. Products with Stock Less Than 10:")
print(low_stock_items)
print("-" * 30)
del inventory["Fez Cap"]
print("4. Inventory after Deleting Discontinued Product (Fez Cap):")
print(inventory)
print("-" * 30)
print("5. Listing All Products and Quantities:")
for product, quantity in inventory.items():
    print(f"Product: {product}, Stock: {quantity}")