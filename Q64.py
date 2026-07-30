students = ["Ali", "Ahmed", "Sara", "Ayesha"]
marks = [82, 91, 75, 95]

highest = marks[0]
topper = students[0]

for i in range(len(marks)):
    if marks[i] > highest:
        highest = marks[i]
        topper = students[i]

print("Topper:", topper)
print("Marks:", highest)