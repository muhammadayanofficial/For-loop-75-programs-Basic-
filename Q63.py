items = ["Laptop", "Mouse", "Keyboard", "Monitor"]
prices = [80000, 2000, 3500, 25000]

total = 0

for price in prices:
    total += price

if total >= 100000:
    discount = total * 0.25
elif total >= 50000:
    discount = total * 0.15
else:
    discount = total * 0.05

final = total - discount

print("Total:", total)
print("Discount:", discount)
print("Final:", final)