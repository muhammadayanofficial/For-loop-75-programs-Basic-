foods = ["Burger", "Pizza", "Fries", "Drink"]
prices = [800, 1800, 500, 300]

bill = 0

for price in prices:
    bill += price

gst = bill * 0.15
final_bill = bill + gst

print("Bill:", bill)
print("GST:", gst)
print("Final Bill:", final_bill)