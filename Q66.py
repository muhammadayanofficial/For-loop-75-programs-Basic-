players = ["Babar", "Rizwan", "Shaheen", "Haris"]
runs = [65, 102, 18, 44]

highest = runs[0]
player = players[0]

for i in range(len(runs)):
    if runs[i] > highest:
        highest = runs[i]
        player = players[i]

print("Man of the Match:", player)