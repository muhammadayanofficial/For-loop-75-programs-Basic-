seats = ["Available", "Booked", "Available", "Booked"]

count = 0

for seat in seats:
    if seat == "Available":
        count += 1

print("Available Seats:", count)