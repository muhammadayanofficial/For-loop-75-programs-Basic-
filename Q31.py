rooms = [101, 102, 103, 104]
status = ["Booked", "Available", "Booked", "Available"]

for i in range(len(rooms)):
    if status[i] == "Available":
        print("Room", rooms[i], "is Available")
    else:
        print("Room", rooms[i], "is Booked")