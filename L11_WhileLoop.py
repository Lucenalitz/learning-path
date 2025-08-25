# While Loop = A statement that will execute it's block of code,
#              as long as it's condition remains true.

# while 1==1 :
#    print("Help I'm stuck in a loop!")    # This is an example of an infinite loop.

Name = "" # We can also write None on it!

while len(Name) == 0: # Instead of writing len(Name) we can use not Name
    Name = input("Enter your name: ")

print("Hello " + Name)