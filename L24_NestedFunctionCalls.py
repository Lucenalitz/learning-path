# Nested Function Calls = Function calls inside other function calls
#                         innermost function calls are resolved first
#                         returned  value is used as argument for the next outer function

#Num = input("Enter a whole positive number: ")
#Num = float(Num)
#Num = abs(Num)
#Num = round(Num)
#print(Num)

print(round(abs(float(input("Enter a whole positive number: ")))))