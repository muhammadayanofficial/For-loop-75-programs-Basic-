employees = ["Ali", "Ahmed", "Sara"]
salary = [30000, 70000, 45000]

for i in range(len(employees)):
    if salary[i] < 50000:
        bonus = salary[i] * 0.10
    else:
        bonus = 0

    print(employees[i])
    print("Salary:", salary[i])
    print("Bonus:", bonus)