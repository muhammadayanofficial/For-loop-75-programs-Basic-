products = ["Mouse", "Keyboard", "Monitor"]
prices = [1500, 2500, 18000]

for i in range(len(products)):
    print(products[i], "-", prices[i])

    if prices[i] >= 5000:
        print("Free Shipping")