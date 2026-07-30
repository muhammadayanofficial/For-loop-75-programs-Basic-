medicines = ["Panadol", "Vitamin C", "Syrup"]
prices = [250, 600, 450]

total = 0

for price in prices:
    total += price

if total >= 1000:
    discount = total * 0.10
else:
    discount = 0

print("Final Bill:", total - discount)