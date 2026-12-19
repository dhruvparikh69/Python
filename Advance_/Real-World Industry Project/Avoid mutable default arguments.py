# This is a common Python interview and debugging topic.

#Avoid:

def add_employee(name, employees=[]):
    employees.append(name)
    return employees

# The same list can be reused across function calls.

# Better:

def add_employee(name, employees=None):

    if employees is None:
        employees = []

    employees.append(name)

    return employees

print(add_employee("Rahul"))
print(add_employee("Priya"))
