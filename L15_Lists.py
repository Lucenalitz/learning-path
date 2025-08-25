# Lists = Used to store multiple items in a single variable.

Food = ["Spaghetti","Pizza","Hamburger","Beef","Apple"]

Food[4] = "Pear"

print(Food[0])

Food.append("Cheese")
Food.remove("Beef")
Food.pop()
Food.sort()
Food.clear()

for x in Food:
    print(x)