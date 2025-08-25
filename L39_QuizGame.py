# --------------------------

def New_Game():
    
    Guesses = []
    Correct_Guesses = 0
    Question_Num = 1

    for key in Questions:
        print("--------------------------")
        print(key)
        for i in Options[Question_Num-1]:
            print(i)
        Guess = input("Enter A, B, C or D: ")
        Guess = Guess.upper()
        Guesses.append(Guess)

        Correct_Guesses += Check_Answer(Questions.get(key),Guess)
        Question_Num += 1

    Display_Score(Correct_Guesses, Guesses)

# --------------------------

def Check_Answer(Answer,Guess):
    if Answer == Guess:
        print("CORRECT!")
        return 1
    else:
        print("WRONG!")
        return 0

# --------------------------

def Display_Score(Correct_Guesses, Guesses):
    print("--------------------------")
    print("RESULTS")
    print("--------------------------")

    print("Answers: ", end="")
    for i in Questions:
        print(Questions.get(i), end=" ")
    print()

    print("Guesses: ", end="")
    for i in Guesses:
        print(i, end=" ")
    print()

    Score = int((Correct_Guesses/len(Questions))*100)
    print("Your score is: "+str(Score)+"%")

# --------------------------

def Play_Again():
    Response = input("Do you wish to play again? (Y/N): ")
    Response = Response.upper()
    if Response == "Y":
        return True
    else:
        return False

# --------------------------

Questions = {
    "Who created Python?: ": "A",
    "What year was Python created?: ": "C",
    "Python is tributed to which comedy group?: ": "B",
    "Is the Earth round?: ": "A"
}

Options = [["A. Guido van Rossum", "B. Elon Musk", "C. Bill Gates", "D. Jeffrey Bezos"],
          ["A. 1989", "B. 2000", "C. 1991", "D. 2016"],
          ["A. Lonely Island", "B. Monty Python", "C. Smosh", "D. SNL"],
          ["A. True", "B. False", "C. Sometimes", "D. What's Earth?"]]

New_Game()

while Play_Again():
    New_Game()

print("Bye!")