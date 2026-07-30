overs = [6, 12, 8, 15, 10]

total = 0

for run in overs:
    total += run

print("Total Score:", total)

for run in overs:
    if run >= 10:
        print(run, "- Great Over")