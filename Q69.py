patients = ["Ali", "Sara", "Ahmed"]
bill = [5000, 12000, 3000]

for i in range(len(bill)):
    if bill[i] >= 10000:
        discount = bill[i] * 0.10
    else:
        discount = 0

    final = bill[i] - discount

    print(patients[i], final)