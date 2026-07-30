recharges = [500, 1500, 800, 2500]

for amount in recharges:
    if amount >= 1000:
        cashback = amount * 0.05
    else:
        cashback = 0

    print("Recharge:", amount)
    print("Cashback:", cashback)