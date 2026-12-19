def employee(name, salary, department):
    print(name, salary, department)

details = ("Rahul", 50000, "IT")

employee(*details)

#################################

def employee(name, salary, department):
    print(name, salary, department)

details = {
    "name": "Priya",
    "salary": 600000,
    "department": "HR"
}

employee(**details)