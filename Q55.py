hours = [2, 5, 8]

for h in hours:
    bill = h * 200

    if h >= 6:
        bill -= 100

    print("Bill:", bill)