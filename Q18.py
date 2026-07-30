students = ["Ali", "Ahmed", "Sara", "Ayesha"]
marks = [85, 45, 72, 30]

for i in range(len(students)):
    print(students[i], "-", marks[i])

    if marks[i] >= 40:
        print("Pass")
    else:
        print("Fail")