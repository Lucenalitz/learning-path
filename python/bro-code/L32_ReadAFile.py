try:
    with open("Print.p") as file:
        print(file.read())
except FileNotFoundError:
    print("That file wasn't found. :(")

# print(file.closed) Check if the file is closed (After opening it) and say if it's true or false!