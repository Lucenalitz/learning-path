Text = "This is a file that I have written using Python!"

with open("Test.txt","w") as file: # For the value written after the comma, we can use R (Read), 
    file.write(Text)               #                                                   W (Write),
                                   #                                                   A (Append).