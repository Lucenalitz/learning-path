class Car:

    Wheels = 4 # Class variable

    def __init__(self,Make,Model,Year,Color):

        self.Make = Make # Instance Variable
        self.Model = Model # Instance Variable
        self.Year = Year # Instance Variable
        self.Color = Color # Instance Variable

    def Drive(self):
        print("This " + self.Model + " is driving!")

    def Stop(self):
        print("This " + self.Model + " is stopped!")
    
Car_1 = Car("Chevy","Corvette",2021,"Blue")
Car_2 = Car("Ford","Mustang",2022,"Red")

Car.Wheels = 2
Car_1.Wheels = 3

print(Car_1.Wheels)
print(Car.Wheels)
print(Car_2.Wheels)