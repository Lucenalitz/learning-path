# Str.Format = Optional method that gives users
#              More control when displaying output.
# Using or verse of the song "Hey Diddle Diddle"

Animal = "cow"
Item = "moon"

print("The " + Animal + " jumped over the " + Item)
print("The {} jumped over the {}".format(Animal,Item))
print("The {1} jumped over the {0}".format(Animal,Item)) # Positional Argument
print("The {Animal} jumped over the {Item}".format(Animal="cow",Item="moon")) # Keyword Argument

Text = "The {} jumped over the {}"
print(Text.format(Animal,Item))

Name = "Luigi"

print("Hello, my name is {}".format(Name))
print("Hello, my name is {:10}. Nice to meet you".format(Name))
print("Hello, my name is {:<10}. Nice to meet you".format(Name))
print("Hello, my name is {:>10}. Nice to meet you".format(Name))
print("Hello, my name is {:^10}. Nice to meet you".format(Name))

Pi = 3.14159
Number = 1000

print("The number Pi is: {:.2f}".format(Pi))
print("The number is {:,}".format(Number))
print("The number is {:b}".format(Number))
print("The number is {:o}".format(Number))
print("The number is {:x}".format(Number))
print("The number is {:e}".format(Number))