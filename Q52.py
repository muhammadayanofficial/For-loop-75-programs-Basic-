tickets = [2, 4, 1]
price = 800

for t in tickets:
    bill = t * price

    if bill >= 3000:
        bill = bill - 300

    print("Bill:", bill)