products = ["Rice", "Oil", "Sugar", "Tea", "Milk"]
stock = [15, 3, 7, 2, 20]

count = 0

for i in range(len(products)):
    if stock[i] < 5:
        print(products[i], "- Restock Required")
        count += 1

print("Low Stock Items:", count)