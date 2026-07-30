packages = ["Basic", "Standard", "Premium"]
prices = [1000, 2000, 3500]

for i in range(len(packages)):
    print(packages[i], "-", prices[i])

    if prices[i] > 2500:
        print("Unlimited Data")