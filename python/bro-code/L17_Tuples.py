# Tuples = Collection which is ordered and unchangeable
#          Used to group together related data.

Student = ("Luigi",14,"Male")

print(Student.count("Luigi"))
print(Student.index("Male"))

for x in Student:
    print(x)
if "Luigi" in Student:
    print("Welcome!")