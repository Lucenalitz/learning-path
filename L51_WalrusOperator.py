# Walrus Operator :=
 
# New to Python 3.8
# Assignment Expression AKA Walrus Operator.
# Assign values to variables as part of a larger expression. 

#foods = list()
#while True:
#    food = input("What food do you like?: ")
#    if food == "quit":
#        break
#    foods.append(food)

foods = list()
while food := input("What food do you like?: ") != "quit":
    foods.append(food)