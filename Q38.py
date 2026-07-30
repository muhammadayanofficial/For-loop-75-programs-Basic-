orders = [450, 1200, 800, 1600]

for order in orders:
    if order >= 1000:
        print(order, "- Free Delivery")
    else:
        print(order, "- Delivery Charges Apply")