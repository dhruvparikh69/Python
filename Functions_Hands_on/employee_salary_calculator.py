# Function to calculate salary and return it as a dictionary
def calculate_salary(basic_salary):
    hra = basic_salary * 0.20
    pf = basic_salary * 0.12
    gross = basic_salary + hra
    net = gross - pf
    
    salary_data = {
        "basic": basic_salary,
        "hra": hra,
        "pf": pf,
        "gross": gross,
        "net": net
    }
    
    return salary_data


def display_salary(name, emp_id, salary):
    print("\n====================================")
    print("       EMPLOYEE SALARY SLIP")
    print("====================================")
    print("Employee Name :", name)
    print("Employee ID   :", emp_id)
    print("------------------------------------")
    
    print("Basic Salary  : ₹", salary["basic"])
    print("HRA (20%)     : ₹", salary["hra"])
    print("Gross Salary  : ₹", salary["gross"])
    print("------------------------------------")
    print("Employee PF   : ₹", salary["pf"])
    print("Net Salary    : ₹", salary["net"])
    print("====================================")


def employee_salary():
    name = input("Enter employee name: ")
    emp_id = input("Enter employee ID: ")
    basic = float(input("Enter basic salary: ₹")) 
   
    final_salary_dict = calculate_salary(basic)
   
    display_salary(name, emp_id, final_salary_dict)

employee_salary() 