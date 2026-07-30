students = ["Ali", "Ahmed", "Sara"]
marks = [92, 68, 85]

for i in range(len(students)):
    if marks[i] >= 85:
        print(students[i], "- Scholarship")
    else:
        print(students[i], "- No Scholarship")