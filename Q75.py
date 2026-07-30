products = ["TV", "Laptop", "Phone"]
stock = [4, 10, 2]

for i in range(len(products)):
    if stock[i] <= 3:
        print(products[i], "Urgent Restock")