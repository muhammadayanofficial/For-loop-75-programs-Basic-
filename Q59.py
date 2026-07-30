brands = ["Sony", "JBL", "Boat"]
prices = [12000, 8000, 3500]

for i in range(len(brands)):
    if prices[i] > 10000:
        print(brands[i], "- Premium")
    else:
        print(brands[i], "- Standard")