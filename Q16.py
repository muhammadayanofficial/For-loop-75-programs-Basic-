items = ["Milk", "Eggs", "Sugar", "Coldrinl"]
prices = [2000, 1200, 4322, 2300]

total = 0

for price in prices:
    total = total + price
print("Total Bill: ", total)
    
if total >= 10000:
    discount = total * 0.20
elif total >= 5000:
    discount = total * 0.10
    
else:
    discount = 0

final_bill = total - discount


print("Discount:", discount)
print("Final Bill:", final_bill)