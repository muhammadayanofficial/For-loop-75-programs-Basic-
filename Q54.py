laptops = ["Dell", "HP", "Lenovo"]
stock = [5, 0, 3]

for i in range(len(laptops)):
    if stock[i] > 0:
        print(laptops[i], "- In Stock")
    else:
        print(laptops[i], "- Out of Stock")