distance = [3, 8, 12]
fare_per_km = 50

for km in distance:
    fare = km * fare_per_km

    if km > 10:
        fare += 100

    print("Fare:", fare)