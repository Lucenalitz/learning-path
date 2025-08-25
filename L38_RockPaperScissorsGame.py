import random

while True:

    Choices = ["Rock","Paper","Scissors"]

    Computer = random.choice(Choices)
    Player = None

    while Player not in Choices:
        Player = input("Rock, Paper or Scissors?: ").capitalize()

    if Player == Computer:
        print("Player: ",Player)
        print("Computer: ",Computer)
        print("Tie!")

    elif Player == "Rock":
        if Computer == "Scissors":
            print("Player: ",Player)
            print("Computer: ",Computer)
            print("You win!")
        if Computer == "Paper":
            print("Player: ",Player)
            print("Computer: ",Computer)
            print("You lose!")

    elif Player == "Paper":
        if Computer == "Scissors":
            print("Player: ",Player)
            print("Computer: ",Computer)
            print("You lose!")
        if Computer == "Rock":
            print("Player: ",Player)
            print("Computer: ",Computer)
            print("You win!")

    elif Player == "Scissors":
        if Computer == "Rock":
            print("Player: ",Player)
            print("Computer: ",Computer)
            print("You lose!")
        if Computer == "Paper":
            print("Player: ",Player)
            print("Computer: ",Computer)
            print("You win!")
    
    Play_Again = input("Play again? (Yes/No): ").capitalize()

    if Play_Again != "Yes":
        break

print("Bye!")