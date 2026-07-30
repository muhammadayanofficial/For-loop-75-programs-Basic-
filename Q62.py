income = [30000, 70000, 120000]

for amount in income:
    if amount >= 100000:
        tax = amount * 0.15
    elif amount >= 50000:
        tax = amount * 0.10
    else:
        tax = 0

    print("Income:", amount)
    print("Tax:", tax)