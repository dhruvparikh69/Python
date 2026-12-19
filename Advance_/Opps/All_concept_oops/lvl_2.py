# Public Members 

class Student:
    def __init__(self, name):
        self.name = name

student1 = Student("Dhruv")

print(student1.name)


# Protected Members 

class Student:
    def __init__(self, name):
        self._name = name

student1 = Student("Dhruv")

print(student1._name)

# Private Members 

class Student:

    def __init__(self, name):
        self.__name = name

    def show(self):
        print(self.__name)

student1 = Student("Dhruv")

student1.show()

# name Mangling 

class Student:
    def __init__(self, name):
        self.__name = name

student1 = Student("Dhruv")

print(student1.__Student_name)


# Object variable 

class Student:
    def __init__(self, name):
        self.name = name

student1 = Student("Dhruv")

print(student1.name)

#####################################################################################

# public Members 

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

student = Student("Rahul", 21)

print(student.name)
print(student.age)

# private Members 

class Student:
    def __init__(self, name):
        self._name = name

    def display(self):
        print(self._name)

student = Student("Rahul")

student.display()

print(student._name)

# Private Members

class Student:
    def __init__(self, name):
        self.__name = name

    def display(self):
        print(self.__name)

student = Student("Rahul")

student.display()

# name Mangling 

class Student:
    def __init__(self, name):
        self.__name = name

student = Student("Rahul")

print(student._Student__name)

# getter 

class Student:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

student = Student("Rahul")

print(student.get_name())

# Setter


class Student:
    def __init__(self, name):
        self.__name = name

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name

student = Student("Rahul")

print(student.get_name())

student.set_name("Amit")

print(student.get_name())

# property

class Student:
    def __init__(self, name):
        self.__name = name 

    @property
    def name(self):
        return self.__name

student = Student("Rahul")

print(student.name)


# @property setter 

class Student:
    def __init__(self, name):
        self.__name = name


    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

student = Student("Rahul")

print(student.name)

student.name = "Amit"

print(student.name)



class Student:
    def __init__(self, age):
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if age >= 0:
            self.__age = age
        else:
            print("Age cannot be negative")

student = Student(21)

print(student.age)

student.age = 25

print(student.age)

student.age = -5

class BankAccount:

    def _init_(self, account_holder, balance):
        self.account_holder = account_holder
        self._account_type = "Savings"
        self.__balance = balance

    
    @property
    def balance(self):
        return self.__balance

    
    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance cannot be negative")


account = BankAccount("Rahul", 5000)

print(account.account_holder)

print(account._account_type)


print(account.balance)


account.balance = 7500

print(account.balance)