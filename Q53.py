mobiles = ["Samsung", "iPhone", "Infinix"]
prices = [45000, 180000, 30000]

for i in range(len(mobiles)):
    if prices[i] > 100000:
        print(mobiles[i], "- Premium")
    else:
        print(mobiles[i], "- Budget")