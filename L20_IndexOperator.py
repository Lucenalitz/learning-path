# Index Operator[] = Gives access to a sequence's element (str,list,tuples)

Name = "Luigi Lucena"

#if(Name[0].islower()):
#    Name = Name.capitalize()

First_Name = Name[:5].upper()
Last_Name = Name[6:].lower()
Last_Character = Name[-1]

print(First_Name)
print(Last_Name)
print(Last_Character)