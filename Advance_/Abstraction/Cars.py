from abc import ABC, abstractmethod

# Abstract Class
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

# Child Class 1
class Car(Vehicle):

    def start(self):
        print("Car Started")

# Child Class 2
class Bike(Vehicle):

    def start(self):
        print("Bike Started")

# Child Class 3
class Bus(Vehicle):

    def start(self):
        print("Bus Started")


# Creating Objects
car = Car()
bike = Bike()
bus = Bus()

# Calling Methods
car.start()
bike.start()
bus.start()