users = ["Ali", "Ahmed", "Sara"]
plan = ["Free", "Premium", "Free"]

for i in range(len(users)):
    if plan[i] == "Premium":
        print(users[i], "- No Ads")
    else:
        print(users[i], "- Ads Enabled")