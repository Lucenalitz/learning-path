# If Statement = A block of code that will only execute if it's condition is true.

Age = int(input("How old are you?: "))

if Age == 100:
    print("You are a century old!")
elif Age >= 18:
    print("You are an adult!")
elif Age <= 0:
    print("You haven't been born yet!")
else:
    print("You are a child!")

