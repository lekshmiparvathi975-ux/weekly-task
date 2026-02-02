# Independent report generation functions
def sales_report():
    print("\n--- Sales Report ---")
    print("Total Sales: 50,000")
    print("Profit: 12,000")


def employee_report():
    print("\n--- Employee Report ---")
    print("Total Employees: 25")
    print("Active Employees: 22")


def inventory_report():
    print("\n--- Inventory Report ---")
    print("Total Items: 120")
    print("Out of Stock: 10")


# Central function to call reports
def run_report(report_name):
    reports = {
        "sales": sales_report,
        "employee": employee_report,
        "inventory": inventory_report
    }

    if report_name in reports:
        reports[report_name]()
    else:
        print("Report not found!")


# Main Program
def main():
    print("Available Reports: sales, employee, inventory")
    choice = input("Enter report name: ").lower()
    run_report(choice)


# Run Program
main()
