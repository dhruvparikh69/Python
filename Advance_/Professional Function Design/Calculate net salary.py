# normal version 
# def calc(a,b,c):
#     x= a + b
#     y = x - c
#     return y

# This works, but other developers may struggle to understand it.

# proper version 

def calculate_net_salary(
        basic_salary,
        allowances,
        deducctions
):
    """
    Claculate employee net salary.

    Args:
        basic_salary: Employee's basic salary.
        allowances: Total salary aloowances.
        deductions: Total salary deductions.
    
        Returns:
            Net salary amount.
    """

    gross_salary = basic_salary + allowances

    net_salary = gross_salary - deducctions

    return net_salary

salary = calculate_net_salary(
    basic_salary=40000,
    allowances=10000,
    deducctions=5000
)

print("Net Salary:", salary)