# Dictionary to store employee data
employees = {}


# Function to add employee data
def add_employee(emp_id, name, basic_salary):
    employees[emp_id] = {
        "name": name,
        "basic": basic_salary
    }
    print("Employee added successfully!")


# Function to calculate salary dynamically
# bonus and deduction have default values
def calculate_salary(basic, bonus=0, deduction=0):
    gross_salary = basic + bonus
    net_salary = gross_salary - deduction
    return gross_salary, net_salary


# Function to generate payroll report
def generate_report():
    print("\n--- Payroll Report ---")
    for emp_id, data in employees.items():
        basic = data["basic"]

        # Flexible function call with only basic salary
        gross, net = calculate_salary(basic)

        print("Employee ID:", emp_id)
        print("Name:", data["name"])
        print("Basic Salary:", basic)
        print("Gross Salary:", gross)
        print("Net Salary:", net)
        print("----------------------")


# Main Program
def main():
    while True:
        print("\n--- Payroll Management System ---")
        print("1. Add Employee")
        print("2. Generate Payroll Report")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            emp_id = input("Enter employee ID: ")
            name = input("Enter name: ")
            basic = float(input("Enter basic salary: "))
            add_employee(emp_id, name, basic)

        elif choice == "2":
            generate_report()

        elif choice == "3":
            print("Exiting system...")
            break

        else:
            print("Invalid choice!")


# Run Program
main()
