# Loop Control Statements = Changes a Loop execution from its normal sequence.

# Break = Used to terminate the loop entirely.
# Continue = Skips to the next iteration of the loop.
# Pass = Does nothing, acts as a placeholder.

while True:
    Name = input("Enter your name: ")
    if Name != "":
        break

Phone_Number = "123-456-7890"

for i in Phone_Number:
    if i == "-":
        continue
    print(i, end="")

for i in range(1,21):
    if i == 13:
        pass
    else:
        print(i)