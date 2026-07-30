pets = ["Cat", "Dog", "Rabbit"]
price = [15000, 25000, 12000]

for i in range(len(pets)):
    if price[i] > 20000:
        print(pets[i], "- Premium Pet")
    else:
        print(pets[i], "- Standard Pet")