# Logical Operators (and,or,not) = Used to check if two or more conditional statements are true.

Temp = int(input("What is the temperature outside?: "))

if Temp >= 0 and Temp <= 30:
    print("The temperature is good today.")
    print("Go outside!")
elif Temp < 0 or Temp > 30:
    print("The temperature is bad today.")
    print("Stay inside!")

# The Not operator flips the statement: If it's true, it turns into false and vice versa.

#if not(Temp >= 0 and Temp <= 30):
    #print("The temperature is bad today.")
    #print("Stay inside!")
#elif not(Temp < 0 or Temp > 30):
    #print("The temperature is good today.")
    #print("Go outside!")