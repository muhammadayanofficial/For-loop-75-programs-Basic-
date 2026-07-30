transactions = [5000, -1000, 2000, -1500, 3000]

balance = 0

for amount in transactions:
    balance += amount

print("Final Balance:", balance)

if balance < 0:
    print("Warning! Negative Balance")
else:
    print("Account is Active")