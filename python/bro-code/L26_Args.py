# *Args = Parameter that will pack all arguments into a tuple.
#         Useful so that a function can accept a varying amount of arguments.

def Add(*Args):
    Sum = 0
    Args = list(Args)
    Args[0] = 0
    for i in Args:
        Sum += i 
    return Sum

print(Add(1,2,3,4,5,6))