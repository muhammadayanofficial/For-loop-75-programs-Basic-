products = ["Rice", "Milk", "Oil", "Sugar"]
search = "Oil"

found = False

for product in products:
    if product == search:
        found = True

if found:
    print("Product Found")
else:
    print("Product Not Found")