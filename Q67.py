employees = ["Ali", "Ahmed", "Sara"]
salary = [35000, 65000, 45000]

for i in range(len(employees)):
    if salary[i] < 50000:
        salary[i] += 5000
    else:
        salary[i] += 10000

    print(employees[i], salary[i])