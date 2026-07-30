units = [120, 250, 350]

for unit in units:
    bill = unit * 45

    if unit > 300:
        bill += 500

    print("Bill:", bill)