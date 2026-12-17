# Type Casting = Converts the Data Type of a value to another Data Type.

X = 1  # Int
Y = 2.0  # Float
Z = "3"  # Str

X = str(X)
Y = int(Y) # This is permanent
Z = int(Z) # Now I can do math with my str

print("X is "+(X))
print(Y) # If I type print(int(Y)), it'll not be permanent but it will have the same result
print(Z*3) # If I type print(Z*3), it'll type 333 because we can't do math with str