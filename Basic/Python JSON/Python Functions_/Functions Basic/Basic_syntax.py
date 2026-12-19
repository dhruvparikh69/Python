# 1. Define a function

def greet():
    print("Hello!")
greet()

# Call a function 

def add(a, b):
    return a + b 
print(add(2, 3)) 

# Function with a parameter 

def greet_user(name = "Guest"):
    print("Hi " + name)

greet_user()
greet_user("Raj")

# return a value 

def add(a, b):
    return a + b
print(add(2,3))

# Functions with 2 parameters 

def add(a, b):
    return a + b
print(add(4, 6))

# 6. Default parameter

def greet(name = "Guest"):
    return "Hello " + name
print(greet())

# 7. Multiple parameters

def total(*numbers):
    return sum(numbers)
print(total(1, 2, 3))

# 8. Keyword arguments

def details(**data):
    return data
print(details(age=20))
