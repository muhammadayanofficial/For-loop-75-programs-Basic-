patients = ["Ali", "Ahmed", "Sara", "Ayesha"]
priority = ["Normal", "Emergency", "Normal", "Emergency"]

for i in range(len(patients)):
    if priority[i] == "Emergency":
        print(patients[i], "- Priority")
    else:
        print(patients[i], "- Normal")