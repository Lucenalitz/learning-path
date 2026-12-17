# Exception = Events detected during execution that interrupt the flow of a program.

try:
    Numerator = int(input("Enter a number to divide: "))
    Denominator = int(input("Enter a number to divide by: "))
    Result = Numerator / Denominator
except ZeroDivisionError:
    print("You can't divide by zero!")
except ValueError:
    print("Enter only numbers, please!")
except Exception:
    print("Something went wrong! :(")
else:
    print(Result)
finally:
    print("This will always execute!")