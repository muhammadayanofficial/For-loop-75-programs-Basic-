products = ["Milk", "Rice", "Oil", "Sugar"]
quantity = [2, 10, 4, 15]

for i in range(len(products)):
    if quantity[i] < 5:
        print(products[i], "- Restock Required")
    else:
        print(products[i], "- Stock Available")