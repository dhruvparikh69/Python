class Vehicle:

    def start(self):
        print("Vehicle Started")

class Car(Vehicle):

    def start(self):
        print("Car started")

class Bike(Vehicle):

    def start(self):
        print("Bike started")

class Bus(Vehicle):

    def start(self):
        print("Bus Started")

vehicles = [
    Car(),
    Bike(),
    Bus()
]

for vehicle in vehicles:
    vehicle.start()