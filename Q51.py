students = ["Ali", "Sara", "Ahmed"]
fees = ["Paid", "Unpaid", "Paid"]

for i in range(len(students)):
    if fees[i] == "Paid":
        print(students[i], "- Allowed")
    else:
        print(students[i], "- Pay Fee First")