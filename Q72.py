customers = ["Ali", "Ahmed", "Sara"]
bill = [2500, 6000, 4500]

for i in range(len(customers)):
    if bill[i] >= 5000:
        final = bill[i] - (bill[i] * 0.15)
    else:
        final = bill[i]

    print(customers[i], final)