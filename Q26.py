
items = ["Shoes", "Watch", "Bag"]
prices = [3000, 1200, 2500]

for i in range(len(items)):
    print(items[i], "-", prices[i])

    if prices[i] > 2000:
        print("Premium Product")