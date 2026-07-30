ages = [8, 20, 65]

for age in ages:
    if age < 12:
        print("Half Ticket")
    elif age >= 60:
        print("Senior Discount")
    else:
        print("Full Ticket")