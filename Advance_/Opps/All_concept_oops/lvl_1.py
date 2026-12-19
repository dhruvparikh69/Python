class Student:
    def study(self):
        print("Student is studying")

student1 = Student()
student1.study()

# class

class Student:
    name = "Dhruv"
    age = 16


# Object 

class Student:
    name = "Dhruv"

student1 = Student()

print(student1.name)

# Attributes

class Student:
    name = "Dhruv"
    age = 16

student1 = Student()

print(student1.name)
print(student1.age)

# Methods

class Student:
    def study(self):
        print("Student is studying")

student1 = Student()
student1.study()

# self

class Student:
    def __init__(self, name):
        self.name = name

student1 = Student("Dhruv")

print(student1.name)


# Init

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Dhruv", 16)

print(student1.name)
print(student1.age)

# Creating Objects

class Car:
    def drive(self):
        print("Car is driving")

car1 = Car()
car1.drive()

# Instance Variables 

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student1 = Student("Dhruv", 16)
student2 = Student("Rahul", 17)

print(student1.name)
print(student2.name)


# Instance Methods

class Student:
    def __init__(self, name):
        self.name = name

    def study(self):
        print(self.name, "is studying")

student1 = Student("Dhruv")
student1.study()

