days = [1, 3, 5]

for d in days:
    rent = d * 1000

    if d >= 5:
        rent -= 500

    print("Rent:", rent)