# Multiple Inheritance = When a child class is derived from more than one parent class.

class Prey:

    def Flee(self):
        print("This animal flees")

class Predator:
    
    def Hunt(self):
        print("This animal is hunting")

class Rabbit(Prey):
    pass

class Hawk(Predator):
    pass

class Fish(Prey, Predator):
    pass

rabbit = Rabbit()
hawk = Hawk()
fish = Fish()

rabbit.Flee()
hawk.Hunt()
fish.Flee()
fish.Hunt()