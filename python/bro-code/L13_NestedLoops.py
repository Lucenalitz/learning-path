# Nested Loops = The "Inner Loop" will finish all of it's interation before
#                finishing one iteration of the "Outer Loop".

Rows = int(input("How many rows?: "))
Columns = int(input("How many Columns?: "))
Symbol = input("Enter a symbol to use: ")

for i in range(Rows):
    for j in range(Columns):
        print(Symbol, end="")
    print()