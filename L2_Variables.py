# Variable = A container for a value. Behaves as the value that it contains.

# These are Strings or str (A series of characters)
First_Name = "Luigi"
Last_Name = "Lucena"
Full_Name = First_Name + " " + Last_Name

print(Last_Name)
print("Hello "+Full_Name)
print(type(First_Name))

# These are Integers or int (A whole Number)
Age = 14
Age += 1

print(Age)
print(type(Age))

# You can only display an int with a str using this code below:
print("Your age is: " + str(Age) )

# These are Floats or Floating Point Number (A Decimal Number)
Height = 1.74

print(Height)
print(type(Height))
print("Your height is: " + str(Height) + "cm")

# These are Booleans or bool (True or False) 
Dog = False

print(Dog)
print(type(Dog))
print("Are you a dog: " + str(Dog))

# Why do we use bool instead of str? Booleans are very useful in if statements.

# And that is all 4 basic Data Types.