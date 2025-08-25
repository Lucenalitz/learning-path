class Car:

    def __init__(self,Make,Model,Year,Color):

        self.Make = Make
        self.Model = Model
        self.Year = Year
        self.Color = Color

    def Drive(self):
        print("This " + self.Model + " is driving!")

    def Stop(self):
        print("This " + self.Model + " is stopped!")
    
Car_1 = Car("Chevy","Corvette",2021,"Blue")
Car_2 = Car("Ford","Mustang",2022,"Red")

print(Car_2.Make)
print(Car_2.Model)
print(Car_2.Year)
print(Car_2.Color)

Car_2.Drive()
Car_2.Stop()