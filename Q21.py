ages = [5, 15, 35, 65]

for age in ages:
    if age < 12:
        print(age, "- Child Ticket")
    elif age >= 60:
        print(age, "- Senior Ticket")
    else:
        print(age, "- Adult Ticket")