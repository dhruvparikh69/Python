# Polymorphism

class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()


# Method Overriding

class Parent:
    def show(self):
        print("Parent Class")

class Child(Parent):
    def show(self):
        print("Child Class")

child = Child()
child.show()


# Duck Typing

class Bird:
    def fly(self):
        print("Bird can fly")

class Airplane:
    def fly(self):
        print("Airplane can fly")

bird = Bird()
airplane = Airplane()

bird.fly()
airplane.fly()


# Operator Polymorphism

print(5 + 10)
print("Hello " + "World")


# Runtime Polymorphism
class Parent:
    def show(self):
        print("Parent Class")

class Child(Parent):
    def show(self):
        print("Child Class")

parent = Child()
parent.show()


# Method Overloading - Python approach

class Addition:
    def add(self, a, b, c=0):
        print(a + b + c)

addition = Addition()
addition.add(10, 20)
addition.add(10, 20, 30)


# Default Arguments

def greet(name="Dhruv"):
    print("Hello", name)

greet()
greet("Rahul")


# args for flexible arguments

def add(*numbers):
    print(sum(numbers))

add(10, 20)
add(10, 20, 30, 40)


# kwargs for flexible arguments

def details(**data):
    print(data)

details(name="Dhruv", age=16)
details(city="Kolhapur", state="Maharashtra")