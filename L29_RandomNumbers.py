import random

X = random.randint(1,6)
Y = random.random()

myList = ["Rock", "Paper", "Scissors"]
Z = random.choice(myList)

Cards = [1,2,3,4,5,6,7,8,9, "J", "Q", "K", "A"]

random.shuffle(Cards)

print(Cards)