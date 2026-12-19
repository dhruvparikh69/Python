# Basic

# Parent class
class Animal:

    def sound(self):
        print("Animal makes a sound")

# Child class
class Dog(Animal):
    def sound(self):
        print("Woof Woof")

dog = Dog()

dog.sound()