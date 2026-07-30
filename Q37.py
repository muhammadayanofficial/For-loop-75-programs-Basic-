members = ["Ali", "Ahmed", "Sara"]
months = [2, 7, 12]

for i in range(len(members)):
    if months[i] >= 12:
        print(members[i], "- Gold Member")
    elif months[i] >= 6:
        print(members[i], "- Silver Member")
    else:
        print(members[i], "- Regular Member")