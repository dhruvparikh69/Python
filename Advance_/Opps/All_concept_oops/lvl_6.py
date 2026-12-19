# __init__ 

class Student:

    def __init__(self, name):
        self.name = name 

student = Student("Rahul")

print(student.name)

########################################

# __str__

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}"

student = Student("Rahul", 20)

print(student)

########################################

# __repr__

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __repr__(self):
        return f"Student('{self.name}', {self.age})"

student = Student("Rahul", 20)

print(repr(student))

#######################################

# __len__

class ShoppingCart:

    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

cart = ShoppingCart(["Laptop", "Mouse", "Keyboard"])

print(len(cart))

########################################

# __ADD__

class Number:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def __str__(self):
        return str(self.value)

a = Number(10)
b = Number(20)

c = a + b

print(c)

########################################

# __sub__

class Number:

    def __init__(self, value):
        self.value = value

    def __sub__(self, other):
        return Number(self.value - other.value)

    def __str__(self):
        return str(self.value)

a = Number(10)
b = Number(20)

c = b - a

print(c)

########################################

# __mul__

class Number:

    def __init__(self, value):
        self.value = value

    def __mul__(self, other):
        return Number(self.value * other.value)

    def __str__(self):
        return str(self.value)

a = Number(10)
b = Number(20)

c = a*b

print(c)

#######################################

 # truediv_() — /

class Number:

    def __init__(self, value):
        self.value = value

    def __truediv__(self, other):
        return Number(self.value / other.value)

    def __str__(self):
        return str(self.value)

a = Number(25)
b = Number(5)

c = a / b

print(c)

