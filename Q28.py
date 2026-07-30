hours = [2, 5, 8, 10]

for h in hours:
    bill = h * 100

    if h > 8:
        bill += 200

    print("Hours:", h)
    print("Bill:", bill)