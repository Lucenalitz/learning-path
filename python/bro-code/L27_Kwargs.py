# **Kwargs = Parameter that will pack all arguments into a dictionary.
#            Useful so that a function can accept a varying amount of keyword arguments.

def Hello(**Kwargs):
    #print("Hello " + Kwargs["First"] + " " + Kwargs["Last"])
    print("Hello",end=" ")
    for key,value in Kwargs.items():
        print(value,end=" ")

Hello(First="Luigi",Middle="Chimenti",Last="Lucena")