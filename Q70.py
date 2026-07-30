balance = [10000, 25000, 50000]

for money in balance:
    interest = money * 0.05
    print("Balance:", money)
    print("Interest:", interest)
    print("New Balance:", money + interest)