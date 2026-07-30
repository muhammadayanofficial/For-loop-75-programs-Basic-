books = ["Python", "Java", "C++", "HTML"]
status = ["Available", "Issued", "Available", "Issued"]

for i in range(len(books)):
    if status[i] == "Available":
        print(books[i], "- Can Borrow")
    else:
        print(books[i], "- Not Available")