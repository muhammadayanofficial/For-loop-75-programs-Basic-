customers = ["Ali", "Sara", "Ahmed"]
plan = ["Basic", "Premium", "Standard"]

for i in range(len(customers)):
    if plan[i] == "Premium":
        print(customers[i], "- HD + Sports")
    else:
        print(customers[i], "-", plan[i])