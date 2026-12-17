# Lambda Function = Function written in 1 line using lambda keyword
#                   accepts any number of arguments, but only has one expression.
#                   (Think of it as a shortcut)
#                   (Useful if needed for a short period of time, throw-away)
#
# Lambda Parameters:Expression 

#def double(x):
#    return x * 2

#print(double(5))

double = lambda x:x * 2
print(double(5))

multiply = lambda x, y:x * y
print(multiply(6,9))

add = lambda x, y, z:x + y + z
print(add(15,23,56))

full_name = lambda first_name, last_name:first_name+" "+ last_name
print(full_name("Luigi","Lucena"))

age_check = lambda age:True if age >= 18 else False
print(age_check(14))