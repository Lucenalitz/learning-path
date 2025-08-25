# Multi-Level Inheritance = When a derived (Child) class inherits another derived (Child) class.

class Organism:

    alive = True

class Animal(Organism):

    def eat(self):
        print("This animal is eating")

class Dog(Animal):

    def bark(self):
        print("This dog is barking")

dog = Dog()

print(dog.alive) # Inherited from the Organism class
dog.eat()        # Inherited from the Animal class
dog.bark()       # Defined in the Dog class