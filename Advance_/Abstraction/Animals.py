from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

# Child Class dog

class Dog(Animal):

    def sound(self):
        print("Woff Woff")

# Child Class Cat

class Cat(Animal):

    def sound(self):
        print("Meow Meow")

# Child Class Cow

class Cow(Animal):

    def sound(self):
        print("Moo Moo")

dog = Dog()
cat = Cat()
cow = Cow()

dog.sound()
cat.sound()
cow.sound()


# this is a test 
# if this appears on git thsi is a successfully thing.
