weights = [2, 6, 10]

for w in weights:
    charges = w * 100

    if w > 5:
        charges += 200

    print("Charges:", charges)