customers = ["Ali", "Ahmed", "Sara"]
balance = [500, 2500, 900]

for i in range(len(customers)):
    if balance[i] < 1000:
        print(customers[i], "- Low Balance")
    else:
        print(customers[i], "- Account OK")