cars = ["Honda", "Toyota", "Suzuki"]
type = ["Basic", "Premium", "Basic"]

for i in range(len(cars)):
    if type[i] == "Premium":
        print(cars[i], "- Rs.1500")
    else:
        print(cars[i], "- Rs.800")