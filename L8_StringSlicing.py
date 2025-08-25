# Slicing = Create a substring by extracting elements from another string.
#           Indexing[] or slice()
#           [Start:Stop:Step]

Name = "Luigi Lucena"

First_Name = Name[:5]          # [0:5]
Last_Name = Name[6:]           # [6:End]
Funky_Name = Name[::2]         # [0:End:2]
Reversed_Name = Name[::-1]     # [0:End:-1]

print(First_Name)
print(Last_Name)
print(Funky_Name)
print(Reversed_Name)

Website1 = "http://google.com"
Website2 = "http://wikipedia.com"

slice = slice(7,-4)

print(Website1[slice])
print(Website2[slice])