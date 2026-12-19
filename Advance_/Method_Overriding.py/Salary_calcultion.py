class Employee:

    def _init_(self, salary):
        self.salary = salary

    def calculate_salary(self):
        return self.salary



class Developer(Employee):

    def calculate_salary(self):

        bonus = self.salary * 20 / 100

        return self.salary + bonus



class Manager(Employee):

    def calculate_salary(self):

        bonus = self.salary * 30 / 100

        return self.salary + bonus



developer = Developer(50000)
manager = Manager(70000)

print(developer.calculate_salary())
print(manager.calculate_salary())



60000.0
91000.0
