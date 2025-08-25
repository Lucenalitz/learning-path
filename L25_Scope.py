# Scope = The region that a variable is recognized.
#         A variable is only available inside the region it's created.
#         A global and locally scoped versions of variables can be created.

Name = "Luigi"          # Global Scope (Available inside & outside of any functions)

def Display_Name():
    Name = "Lucena"     # Local Scope (Available only inside this function)
    print(Name)

print(Name)             # Python will use a sistem called     L = Local 
Display_Name()          # to display the order of the factors E = Enclosing
                        #                                     G = Global
                        #                                     B = Built-in