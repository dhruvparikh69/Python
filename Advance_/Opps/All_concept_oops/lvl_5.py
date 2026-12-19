# Abstraction

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def start(self):
        print("Car Started")

car = Car()
car.start()


# Abstract Class

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass


# Abstract Method

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass


# ABC

from abc import ABC

class Student(ABC):
    pass

student = Student()


# @abstractmethod

from abc import ABC, abstractmethod

class Person(ABC):
    @abstractmethod
    def show(self):
        pass


# Concrete Class

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Bark")

dog = Dog()
dog.sound()


# Concrete Method

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    def stop(self):
        print("Vehicle Stopped")

class Car(Vehicle):
    def start(self):
        print("Car Started")

car = Car()
car.start()
car.stop()