# Function to input employee details
def input_employee_details():
    name = input("Enter employee name: ")
    emp_id = input("Enter employee ID: ")
    basic_salary = float(input("Enter basic salary: "))
    return name, emp_id, basic_salary


# Function to calculate gross salary
def calculate_gross_salary(basic):
    hra = basic * 0.20
    da = basic * 0.10
    gross = basic + hra + da
    return hra, da, gross


# Function to calculate deductions
def calculate_deductions(basic):
    pf = basic * 0.12
    tax = basic * 0.05
    total_deductions = pf + tax
    return pf, tax, total_deductions


# Function to display final salary
def display_salary(name, emp_id, basic, hra, da, gross, pf, tax, deductions, net_salary):
    print("\n------ Salary Slip ------")
    print("Name:", name)
    print("Employee ID:", emp_id)
    print("Basic Salary:", basic)
    print("HRA:", hra)
    print("DA:", da)
    print("Gross Salary:", gross)
    print("PF:", pf)
    print("Tax:", tax)
    print("Total Deductions:", deductions)
    print("Net Salary:", net_salary)


# Main Program
def main():
    name, emp_id, basic = input_employee_details()
    
    hra, da, gross = calculate_gross_salary(basic)
    
    pf, tax, deductions = calculate_deductions(basic)
    
    net_salary = gross - deductions
    
    display_salary(name, emp_id, basic, hra, da, gross, pf, tax, deductions, net_salary)


# Run program
main()
