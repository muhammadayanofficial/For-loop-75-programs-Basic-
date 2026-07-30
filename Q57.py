
units = [15, 35, 60]

for u in units:
    bill = u * 25

    if u > 50:
        bill += 300

    print("Bill:", bill)