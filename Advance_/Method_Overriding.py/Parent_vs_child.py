class Animal:

    def sound(self):
        print("Animal Sound")

class Dog(Animal):

    def sound(self):
        print("Dog Says Woof")


animal = Animal()
dog = Dog()

animal.sound()
dog.sound()